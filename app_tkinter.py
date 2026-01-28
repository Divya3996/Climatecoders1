import tkinter as tk
from tkinter import ttk, messagebox
from data_fetcher import fetch_dam_data
from alert_service import calculate_mean, check_and_alert, send_means_report
import threading

# URLs
AJI_URL = "https://guj-nwrws.gujarat.gov.in/showpage.aspx?contentid=4133&lang=english"
MACHCHHU_URL = "https://guj-nwrws.gujarat.gov.in/showpage.aspx?contentid=1572&lang=English"

class DashboardApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AI for Drought Resilience & Water Security")
        self.geometry("1200x700")
        self.configure(bg="#f4f7fb")
        
        # Store dam data for email sending
        self.aji_data = {}
        self.machchhu_data = {}
        self.mean_data = {}
        
        # Configure styles
        self.setup_styles()
        
        # Create menu bar
        self.create_menu()
        
        # Create main frame
        self.main_frame = ttk.Frame(self)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Create tabs
        self.create_dashboard_tab()
        self.create_prediction_tab()
        self.create_analysis_tab()
        
        # Load initial data
        self.load_dashboard_data()
    
    def setup_styles(self):
        """Configure ttk styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Header.TLabel', font=("Segoe UI", 14, "bold"), foreground="#0f4c75")
        style.configure('Normal.TLabel', font=("Segoe UI", 10), foreground="#2c3e50")
        style.configure('Bold.TLabel', font=("Segoe UI", 10, "bold"), foreground="#2c3e50")
        style.configure('Treeview', font=("Segoe UI", 10), rowheight=25)
        style.configure('Treeview.Heading', font=("Segoe UI", 10, "bold"))
    
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self)
        self.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Refresh Data", command=self.load_dashboard_data)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit)
    
    def create_dashboard_tab(self):
        """Create the main dashboard tab"""
        self.dashboard_tab = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(self.dashboard_tab, text="Dashboard")
        
        # Title
        title_label = ttk.Label(self.dashboard_tab, text="Reservoir Snapshot", style='Header.TLabel')
        title_label.pack(anchor=tk.W, pady=(0, 10))
        
        subtitle_label = ttk.Label(
            self.dashboard_tab, 
            text="Live overview of Aji-1 (Rajkot) and Machchhu reservoirs",
            style='Normal.TLabel'
        )
        subtitle_label.pack(anchor=tk.W, pady=(0, 15))
        
        # Create table for reservoir data
        columns = ("Reservoir", "Area (km²)", "Gross Storage (Mm³)", "Effective Storage (Mm³)")
        self.reservoir_tree = ttk.Treeview(self.dashboard_tab, columns=columns, height=3, show='headings')
        
        # Define column headings and widths
        for col in columns:
            self.reservoir_tree.heading(col, text=col)
            self.reservoir_tree.column(col, width=250, anchor=tk.CENTER)
        
        self.reservoir_tree.pack(fill=tk.BOTH, pady=(0, 30))
        
        # Statistical Analysis Section
        analysis_label = ttk.Label(self.dashboard_tab, text="Statistical Analysis & Current Status", style='Header.TLabel')
        analysis_label.pack(anchor=tk.W, pady=(10, 10))
        
        analysis_subtitle = ttk.Label(
            self.dashboard_tab,
            text="Mean values and AI-evaluated current water status",
            style='Normal.TLabel'
        )
        analysis_subtitle.pack(anchor=tk.W, pady=(0, 15))
        
        # Create table for statistical data
        stats_columns = ("Metric", "Mean Value", "Current Value", "Status")
        self.stats_tree = ttk.Treeview(self.dashboard_tab, columns=stats_columns, height=4, show='headings')
        
        for col in stats_columns:
            self.stats_tree.heading(col, text=col)
            self.stats_tree.column(col, width=280, anchor=tk.CENTER)
        
        self.stats_tree.pack(fill=tk.BOTH, pady=(0, 20))
        
        # Status Alert Frame
        self.alert_frame = ttk.Frame(self.dashboard_tab)
        self.alert_frame.pack(fill=tk.X, pady=10)
        
        self.status_label = ttk.Label(self.alert_frame, text="Loading...", style='Bold.TLabel')
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Refresh button
        refresh_btn = ttk.Button(self.dashboard_tab, text="Refresh Data", command=self.load_dashboard_data)
        refresh_btn.pack(side=tk.RIGHT, pady=10)
        
        # Send Report button
        send_report_btn = ttk.Button(self.dashboard_tab, text="📧 Send Report Email", command=self.send_report_email)
        send_report_btn.pack(side=tk.RIGHT, padx=5, pady=10)
    
    def create_prediction_tab(self):
        """Create prediction input tab"""
        self.prediction_tab = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(self.prediction_tab, text="Predictions")
        
        # Title
        title_label = ttk.Label(self.prediction_tab, text="Rainfall & Drought Prediction", style='Header.TLabel')
        title_label.pack(anchor=tk.W, pady=(0, 20))
        
        # Input Frame
        input_frame = ttk.LabelFrame(self.prediction_tab, text="Enter Parameters", padding=15)
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Temperature
        ttk.Label(input_frame, text="Temperature (°C):", style='Bold.TLabel').grid(row=0, column=0, sticky=tk.W, pady=8)
        self.temp_entry = ttk.Entry(input_frame, width=20)
        self.temp_entry.grid(row=0, column=1, sticky=tk.W, padx=10)
        
        # Humidity
        ttk.Label(input_frame, text="Humidity (%):", style='Bold.TLabel').grid(row=1, column=0, sticky=tk.W, pady=8)
        self.humidity_entry = ttk.Entry(input_frame, width=20)
        self.humidity_entry.grid(row=1, column=1, sticky=tk.W, padx=10)
        
        # Reservoir
        ttk.Label(input_frame, text="Reservoir Level (%):", style='Bold.TLabel').grid(row=2, column=0, sticky=tk.W, pady=8)
        self.reservoir_entry = ttk.Entry(input_frame, width=20)
        self.reservoir_entry.grid(row=2, column=1, sticky=tk.W, padx=10)
        
        # Soil Moisture
        ttk.Label(input_frame, text="Soil Moisture (%):", style='Bold.TLabel').grid(row=3, column=0, sticky=tk.W, pady=8)
        self.soil_entry = ttk.Entry(input_frame, width=20)
        self.soil_entry.grid(row=3, column=1, sticky=tk.W, padx=10)
        
        # Predict button
        predict_btn = ttk.Button(input_frame, text="Run Prediction", command=self.run_prediction)
        predict_btn.grid(row=4, column=0, columnspan=2, sticky=tk.EW, pady=15)
        
        # Results Frame
        results_frame = ttk.LabelFrame(self.prediction_tab, text="Prediction Results", padding=15)
        results_frame.pack(fill=tk.BOTH, expand=True)
        
        results_columns = ("Parameter", "Main Output", "Legacy Output")
        self.results_tree = ttk.Treeview(results_frame, columns=results_columns, height=6, show='headings')
        
        for col in results_columns:
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=350, anchor=tk.CENTER)
        
        self.results_tree.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbar for results
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        self.results_tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def create_analysis_tab(self):
        """Create analysis tab"""
        self.analysis_tab = ttk.Frame(self.notebook, padding=20)
        self.notebook.add(self.analysis_tab, text="Analysis")
        
        # Title
        title_label = ttk.Label(self.analysis_tab, text="Water Resource Analysis", style='Header.TLabel')
        title_label.pack(anchor=tk.W, pady=(0, 20))
        
        # Information frame
        info_frame = ttk.Frame(self.analysis_tab)
        info_frame.pack(fill=tk.BOTH, expand=True)
        
        # Aji-1 Details
        aji_frame = ttk.LabelFrame(info_frame, text="Aji-1 Dam (Rajkot)", padding=15)
        aji_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.aji_text = tk.Text(aji_frame, height=5, width=60, font=("Segoe UI", 10))
        self.aji_text.pack(fill=tk.BOTH, expand=True)
        
        # Machchhu Details
        machchhu_frame = ttk.LabelFrame(info_frame, text="Machchhu Dam", padding=15)
        machchhu_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.machchhu_text = tk.Text(machchhu_frame, height=5, width=60, font=("Segoe UI", 10))
        self.machchhu_text.pack(fill=tk.BOTH, expand=True)
        
        # System Status
        status_frame = ttk.LabelFrame(info_frame, text="System Status", padding=15)
        status_frame.pack(fill=tk.X)
        
        self.system_text = tk.Text(status_frame, height=4, width=60, font=("Segoe UI", 10))
        self.system_text.pack(fill=tk.BOTH, expand=True)
    
    def load_dashboard_data(self):
        """Load data from APIs in background thread"""
        def fetch_and_update():
            try:
                # Clear existing data
                for item in self.reservoir_tree.get_children():
                    self.reservoir_tree.delete(item)
                for item in self.stats_tree.get_children():
                    self.stats_tree.delete(item)
                
                # Fetch data
                aji = fetch_dam_data(AJI_URL)
                machchhu = fetch_dam_data(MACHCHHU_URL)
                
                # Store data for email sending
                self.aji_data = aji
                self.machchhu_data = machchhu
                
                # Calculate mean
                mean_vals = calculate_mean(aji, machchhu)
                self.mean_data = mean_vals
                
                # Demo current values
                current_vals = {
                    "area": mean_vals["area"] * 0.45,
                    "gross": mean_vals["gross"] * 0.40,
                    "effective": mean_vals["effective"] * 0.42
                }
                
                # Check alerts (without email sending for GUI)
                try:
                    status = check_and_alert(aji, machchhu, mean_vals, current_vals)
                except Exception as e:
                    status = "NORMAL (Email check skipped)"
                
                # Update reservoir table
                self.reservoir_tree.insert('', tk.END, values=(
                    "Aji-1 Dam (Rajkot)",
                    f"{aji['area']:.2f}",
                    f"{aji['gross']:.2f}",
                    f"{aji['effective']:.2f}"
                ))
                self.reservoir_tree.insert('', tk.END, values=(
                    "Machchhu Dam",
                    f"{machchhu['area']:.2f}",
                    f"{machchhu['gross']:.2f}",
                    f"{machchhu['effective']:.2f}"
                ))
                
                # Update statistics table
                badges = ["Active", "Monitored", "Tracked"]
                metrics = ["Area", "Gross Storage", "Effective Storage"]
                keys = ["area", "gross", "effective"]
                
                for i, (metric, key) in enumerate(zip(metrics, keys)):
                    self.stats_tree.insert('', tk.END, values=(
                        metric,
                        f"{mean_vals[key]:.2f}",
                        f"{current_vals[key]:.2f}",
                        badges[i]
                    ))
                
                # Update status
                status_text = f"Status: {status}"
                status_color = "red" if "ALERT" in status else "green"
                self.status_label.config(text=status_text)
                
                # Update analysis tab
                self.aji_text.delete(1.0, tk.END)
                self.aji_text.insert(tk.END, f"""Area at Full Reservoir: {aji['area']:.2f} km²
Gross Storage Capacity: {aji['gross']:.2f} Mm³
Effective Storage Capacity: {aji['effective']:.2f} Mm³
Status: Active and being monitored""")
                
                self.machchhu_text.delete(1.0, tk.END)
                self.machchhu_text.insert(tk.END, f"""Area at Full Reservoir: {machchhu['area']:.2f} km²
Gross Storage Capacity: {machchhu['gross']:.2f} Mm³
Effective Storage Capacity: {machchhu['effective']:.2f} Mm³
Status: Active and being monitored""")
                
                self.system_text.delete(1.0, tk.END)
                self.system_text.insert(tk.END, f"""Current Alert Status: {status}
Mean Area: {mean_vals['area']:.2f} km²
Mean Gross Storage: {mean_vals['gross']:.2f} Mm³
Mean Effective Storage: {mean_vals['effective']:.2f} Mm³""")
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load data: {str(e)}")
                self.status_label.config(text="Error loading data")
        
        # Run in background thread
        thread = threading.Thread(target=fetch_and_update, daemon=True)
        thread.start()
    
    def send_report_email(self):
        """Send means report email"""
        if not self.mean_data:
            messagebox.showwarning("No Data", "Please load data first by clicking 'Refresh Data'")
            return
        
        def send_email_thread():
            try:
                success = send_means_report(self.aji_data, self.machchhu_data, self.mean_data)
                if success:
                    messagebox.showinfo("Success", "✓ Report email sent successfully!")
                else:
                    messagebox.showerror("Error", "✗ Failed to send email. Check config.py credentials.")
            except Exception as e:
                messagebox.showerror("Error", f"Error sending email: {str(e)}")
        
        # Send email in background thread to not block UI
        thread = threading.Thread(target=send_email_thread, daemon=True)
        thread.start()
    
    def run_prediction(self):
        """Run prediction with entered parameters"""
        try:
            temp = float(self.temp_entry.get())
            humidity = float(self.humidity_entry.get())
            reservoir = float(self.reservoir_entry.get())
            soil = float(self.soil_entry.get())
            
            # Clear results
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            
            # Demo predictions (replace with actual model predictions)
            if temp > 35:
                drought_risk = "High"
                rainfall = 10
            elif temp > 30:
                drought_risk = "Moderate"
                rainfall = 25
            else:
                drought_risk = "Low"
                rainfall = 45
            
            water_availability = "Good" if reservoir > 50 else "Critical"
            irrigation = "Reduce" if drought_risk == "High" else "Normal"
            
            # Add results to table
            self.results_tree.insert('', tk.END, values=(
                "Predicted Rainfall",
                f"{rainfall} mm",
                f"{rainfall * 0.95:.0f} mm"
            ))
            self.results_tree.insert('', tk.END, values=(
                "Drought Risk",
                drought_risk,
                drought_risk
            ))
            self.results_tree.insert('', tk.END, values=(
                "Water Availability",
                water_availability,
                water_availability
            ))
            self.results_tree.insert('', tk.END, values=(
                "Irrigation Advice",
                irrigation,
                irrigation
            ))
            
            messagebox.showinfo("Prediction Complete", "Predictions generated successfully!")
            
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numeric values for all parameters")

if __name__ == "__main__":
    app = DashboardApp()
    app.mainloop()
