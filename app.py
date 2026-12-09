import threading
import tkinter as tk
from tkinter import ttk
from datetime import datetime

import requests
import tkintermapview

import ratings
from weather import fetch_hourly_forecast


PROVO_LATITUDE = 40.2338
PROVO_LONGITUDE = -111.6585


class SiteCastApp:
    def __init__(root, window):
        root.window = window
        root.window.title("SiteCast - Jobsite Weather Planner")
        root.window.geometry("1200x760")
        root.window.minsize(900, 600)
        root.window.configure(bg="#f3f6f8")

        root.latitude = PROVO_LATITUDE
        root.longitude = PROVO_LONGITUDE
        root.marker = None
        root.forecast_rows = []
        root.timezone_name = "local jobsite time"
        root.selected_date = None
        root.date_buttons = {}
        root.work_start_hour = 7
        root.work_end_hour = 17

        root.create_widgets()
        root.show_provo_location()
        root.start_forecast_request(PROVO_LATITUDE, PROVO_LONGITUDE)

    def create_widgets(root):
        root.window.columnconfigure(0, weight=2, uniform="panels")
        root.window.columnconfigure(1, weight=3, uniform="panels")
        root.window.rowconfigure(0, weight=1)

        left = tk.Frame(root.window, bg="#dfe7ec", padx=8, pady=8)
        left.grid(row=0, column=0, sticky="nsew")
        left.rowconfigure(1, weight=1)
        left.columnconfigure(0, weight=1)

        location_title = tk.Label(
            left,
            text="Jobsite Location",
            font=("TkDefaultFont", 12, "bold"),
            bg="#dfe7ec",
            fg="#17324d",
        )
        location_title.grid(row=0, column=0, sticky="w", pady=(0, 6))

        root.map_widget = tkintermapview.TkinterMapView(
            left,
            width=450,
            height=650,
            corner_radius=6,
        )
        root.map_widget.grid(row=1, column=0, sticky="nsew")
        root.map_widget.set_position(PROVO_LATITUDE, PROVO_LONGITUDE)
        root.map_widget.set_zoom(10)
        root.map_widget.add_left_click_map_command(root.on_map_click)

        right = tk.Frame(root.window, bg="#f3f6f8", padx=12, pady=8)
        right.grid(row=0, column=1, sticky="nsew")
        right.columnconfigure(0, weight=1)
        right.rowconfigure(2, weight=1)

        header = tk.Frame(right, bg="#f3f6f8")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        header.columnconfigure(0, weight=1)

        title = tk.Label(
            header,
            text="SiteCast",
            font=("TkDefaultFont", 18, "bold"),
            bg="#f3f6f8",
            fg="#17324d",
        )
        title.grid(row=0, column=0, sticky="w")

        root.location_label = tk.Label(
            header,
            text="Loading Provo, Utah...",
            font=("TkDefaultFont", 10),
            bg="#f3f6f8",
            fg="#425466",
        )
        root.location_label.grid(row=1, column=0, sticky="w")

        root.status_label = tk.Label(
            header,
            text="Loading forecast...",
            font=("TkDefaultFont", 10),
            bg="#f3f6f8",
            fg="#8a5a00",
        )
        root.status_label.grid(row=2, column=0, sticky="w", pady=(4, 0))

        working_frame = tk.Frame(header, bg="#f3f6f8")
        working_frame.grid(row=3, column=0, sticky="ew", pady=(7, 2))

        tk.Label(
            working_frame,
            text="Crew working hours",
            bg="#f3f6f8",
            fg="#17324d",
            font=("TkDefaultFont", 9, "bold"),
        ).grid(row=0, column=0, sticky="w", padx=(0, 8))
        tk.Label(
            working_frame,
            text="Start",
            bg="#f3f6f8",
            fg="#425466",
        ).grid(row=0, column=1, sticky="w")
        root.start_time_entry = tk.Entry(working_frame, width=11)
        root.start_time_entry.insert(0, "7:00 AM")
        root.start_time_entry.grid(row=0, column=2, padx=(4, 8))
        tk.Label(
            working_frame,
            text="End",
            bg="#f3f6f8",
            fg="#425466",
        ).grid(row=0, column=3, sticky="w")
        root.end_time_entry = tk.Entry(working_frame, width=11)
        root.end_time_entry.insert(0, "5:00 PM")
        root.end_time_entry.grid(row=0, column=4, padx=(4, 8))
        tk.Button(
            working_frame,
            text="Apply Working Hours",
            command=root.apply_working_hours,
            bg="#2f5d7c",
            fg="#ffffff",
            relief="flat",
            padx=8,
            pady=3,
        ).grid(row=0, column=5, padx=(0, 8))
        root.working_error_label = tk.Label(
            working_frame,
            text="",
            bg="#f3f6f8",
            fg="#b42318",
            font=("TkDefaultFont", 9),
        )
        root.working_error_label.grid(row=1, column=0, columnspan=6, sticky="w", pady=(3, 0))

        calendar_frame = tk.LabelFrame(
            right,
            text="Seven-Day Planning Calendar - 7:00 AM to 5:00 PM",
            bg="#f3f6f8",
            fg="#17324d",
            padx=6,
            pady=6,
        )
        calendar_frame.grid(row=1, column=0, sticky="ew", pady=(0, 8))
        for column in range(7):
            calendar_frame.columnconfigure(column, weight=1)

        root.calendar_frame = calendar_frame

        lower = tk.PanedWindow(
            right,
            orient="vertical",
            sashwidth=5,
            bg="#dfe7ec",
        )
        lower.grid(row=2, column=0, sticky="nsew")

        detail_frame = tk.LabelFrame(
            lower,
            text="Rating Reason",
            bg="#ffffff",
            fg="#17324d",
            padx=8,
            pady=8,
        )
        lower.add(detail_frame, height=150)

        root.detail_text = tk.Text(
            detail_frame,
            height=6,
            wrap="word",
            bg="#ffffff",
            fg="#243746",
            relief="flat",
            padx=4,
            pady=4,
        )
        root.detail_text.pack(fill="both", expand=True)
        root.detail_text.insert(
            "1.0",
            "Select a rating to see the weather values and thresholds.\n"
            "All ratings are planning guidance, not safety authorization.",
        )
        root.detail_text.configure(state="disabled")

        table_frame = tk.LabelFrame(
            lower,
            text="Raw Hourly Forecast",
            bg="#ffffff",
            fg="#17324d",
        )
        lower.add(table_frame)

        columns = ("time", "temperature", "precipitation", "wind", "gust")
        root.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=10,
        )
        headings = (
            ("time", "Local Time"),
            ("temperature", "Temp (F)"),
            ("precipitation", "Precip (%)"),
            ("wind", "Wind (mph)"),
            ("gust", "Gust (mph)"),
        )
        for column, heading in headings:
            root.table.heading(column, text=heading)
        root.table.column("time", width=100, anchor="center")
        root.table.column("temperature", width=85, anchor="center")
        root.table.column("precipitation", width=85, anchor="center")
        root.table.column("wind", width=95, anchor="center")
        root.table.column("gust", width=95, anchor="center")

        yscroll = ttk.Scrollbar(table_frame, orient="vertical", command=root.table.yview)
        root.table.configure(yscrollcommand=yscroll.set)
        root.table.grid(row=0, column=0, sticky="nsew")
        yscroll.grid(row=0, column=1, sticky="ns")
        table_frame.rowconfigure(0, weight=1)
        table_frame.columnconfigure(0, weight=1)

    def show_provo_location(root):
        root.location_label.configure(
            text="Provo, Utah  |  40.2338, -111.6585",
        )
        root.marker = root.map_widget.set_marker(
            PROVO_LATITUDE,
            PROVO_LONGITUDE,
            text="Selected jobsite",
        )

    def on_map_click(root, coordinates):
        latitude, longitude = coordinates
        root.latitude = latitude
        root.longitude = longitude
        if root.marker is not None:
            root.marker.delete()
        root.marker = root.map_widget.set_marker(
            latitude,
            longitude,
            text="Selected jobsite",
        )
        root.location_label.configure(
            text="Jobsite: {:.4f}, {:.4f}".format(latitude, longitude),
        )
        root.status_label.configure(
            text="Loading forecast...",
            fg="#8a5a00",
        )
        root.start_forecast_request(latitude, longitude)

    def start_forecast_request(root, latitude, longitude):
        def download():
            try:
                rows, timezone_name = fetch_hourly_forecast(latitude, longitude)
                root.window.after(
                    0,
                    lambda: root.apply_forecast(rows, timezone_name),
                )
            except requests.RequestException as error:
                root.window.after(
                    0,
                    lambda: root.show_network_error(
                        "Network error while retrieving forecast: {}".format(error),
                    ),
                )
            except Exception as error:
                root.window.after(
                    0,
                    lambda: root.show_network_error(str(error)),
                )

        threading.Thread(target=download, daemon=True).start()

    def show_network_error(root, message):
        root.status_label.configure(
            text="Forecast unavailable: " + message,
            fg="#b42318",
        )
        root.forecast_rows = []
        root.render_empty_calendar()
        root.detail_text.configure(state="normal")
        root.detail_text.delete("1.0", "end")
        root.detail_text.insert(
            "1.0",
            "No forecast was loaded. Check your internet connection and try clicking the map again.\n"
            "Ratings are not available and will not be shown as Go.",
        )
        root.detail_text.configure(state="disabled")

    def apply_forecast(root, rows, timezone_name):
        if not rows:
            root.show_network_error("The API returned no hourly forecast rows.")
            return
        root.forecast_rows = rows
        root.timezone_name = timezone_name
        root.status_label.configure(
            text="Forecast loaded - timezone: {}".format(timezone_name),
            fg="#237a57",
        )
        dates = []
        for row in rows:
            date_text = row["time"][:10]
            if date_text not in dates:
                dates.append(date_text)
        root.dates = dates[:7]
        root.selected_date = root.dates[0]
        root.render_calendar()
        root.select_date(root.selected_date)

    def render_empty_calendar(root):
        for child in root.calendar_frame.winfo_children():
            child.destroy()
        root.date_buttons = {}

    def apply_working_hours(root):
        try:
            start_hour, end_hour = ratings.validate_work_hours(
                root.start_time_entry.get(),
                root.end_time_entry.get(),
            )
        except ValueError as error:
            root.working_error_label.configure(text=str(error))
            return

        root.working_error_label.configure(text="")
        root.work_start_hour = start_hour
        root.work_end_hour = end_hour
        root.calendar_frame.configure(
            text="Seven-Day Planning Calendar - {} to {}".format(
                root.format_hour(start_hour),
                root.format_hour(end_hour),
            )
        )
        if root.forecast_rows:
            root.render_calendar()
            if root.selected_date in root.dates:
                root.select_date(root.selected_date)

    def format_hour(root, hour):
        if hour == 0:
            return "12:00 AM"
        if hour < 12:
            return "{}:00 AM".format(hour)
        if hour == 12:
            return "12:00 PM"
        return "{}:00 PM".format(hour - 12)

    def render_calendar(root):
        root.render_empty_calendar()
        activities = (
            ("Crane", "crane"),
            ("Concrete", "concrete"),
            ("Roofing", "roofing"),
        )
        root.calendar_frame.columnconfigure(0, weight=0, minsize=82)
        for column in range(1, 8):
            root.calendar_frame.columnconfigure(column, weight=1)

        date_label = tk.Label(
            root.calendar_frame,
            text="Activity",
            bg="#f3f6f8",
            font=("TkDefaultFont", 9, "bold"),
            fg="#425466",
        )
        date_label.grid(row=0, column=0, sticky="w")
        for column, date_text in enumerate(root.dates, start=1):
            date_label_text = root.format_date_header(date_text)
            date_button = tk.Label(
                root.calendar_frame,
                text=date_label_text,
                relief="flat",
                bg="#edf2f5",
                fg="#17324d",
                font=("TkDefaultFont", 9),
                padx=2,
                pady=4,
                cursor="hand2",
            )
            date_button.grid(row=0, column=column, sticky="ew", padx=1)
            root.date_buttons[date_text] = date_button
            date_button.bind(
                "<Button-1>",
                lambda event, date=date_text: root.select_date(date),
            )

        for row_index, (activity_label, activity_key) in enumerate(activities, start=1):
            label = tk.Label(
                root.calendar_frame,
                text=activity_label,
                bg="#f3f6f8",
                font=("TkDefaultFont", 9, "bold"),
                fg="#425466",
                anchor="w",
                width=10,
            )
            label.grid(row=row_index, column=0, sticky="w", padx=(2, 4))

            for column, date_text in enumerate(root.dates, start=1):
                scheduled = ratings.scheduled_hours(
                    root.forecast_rows,
                    date_text,
                    root.work_start_hour,
                    root.work_end_hour,
                )
                if activity_key == "crane":
                    rating = ratings.daily_crane_rating(scheduled)
                elif activity_key == "concrete":
                    rating = ratings.daily_concrete_rating(scheduled)
                else:
                    rating = ratings.daily_roofing_rating(scheduled)

                rating_label = tk.Label(
                    root.calendar_frame,
                    text=rating,
                    relief="flat",
                    bg=root.rating_color(rating),
                    font=("TkDefaultFont", 8, "bold"),
                    padx=2,
                    pady=5,
                    wraplength=68,
                    fg=root.rating_text_color(rating),
                    cursor="hand2",
                )
                rating_label.grid(row=row_index, column=column, sticky="ew", padx=1, pady=1)
                rating_label.bind(
                    "<Button-1>",
                    lambda event, date=date_text, key=activity_key:
                        root.show_rating(date, key),
                )

        curing_label = tk.Label(
            root.calendar_frame,
            text="Concrete curing",
            bg="#f3f6f8",
            font=("TkDefaultFont", 9, "bold"),
            fg="#425466",
            anchor="w",
            width=12,
        )
        curing_label.grid(row=4, column=0, sticky="w", padx=(2, 4))
        for column, date_text in enumerate(root.dates, start=1):
            status = ratings.overnight_curing_status(
                root.forecast_rows,
                date_text,
                root.work_end_hour,
            )
            status_label = tk.Label(
                root.calendar_frame,
                text=status,
                bg=root.curing_color(status),
                fg=root.curing_text_color(status),
                font=("TkDefaultFont", 8, "bold"),
                padx=2,
                pady=5,
                wraplength=68,
            )
            status_label.grid(row=4, column=column, sticky="ew", padx=1, pady=1)

    def rating_color(root, rating):
        return {
            "Go": "#d9f0df",
            "Caution": "#ffe7a3",
            "No-go": "#f3cccc",
            "Insufficient data": "#e2e5e9",
        }.get(rating, "#e2e5e9")

    def rating_text_color(root, rating):
        return {
            "Go": "#155c3b",
            "Caution": "#6b4300",
            "No-go": "#7a1c1c",
            "Insufficient data": "#475467",
        }.get(rating, "#475467")

    def curing_color(root, status):
        if status == "Warning":
            return "#f3cccc"
        if status == "Watch":
            return "#ffe7a3"
        if status == "No warning":
            return "#d9f0df"
        return "#e2e5e9"

    def curing_text_color(root, status):
        if status == "Warning":
            return "#7a1c1c"
        if status == "Watch":
            return "#6b4300"
        if status == "No warning":
            return "#155c3b"
        return "#475467"

    def format_date_header(root, date_text):
        try:
            date = datetime.strptime(date_text, "%Y-%m-%d")
            return "{} {}/{}".format(
                date.strftime("%a"),
                date.month,
                date.day,
            )
        except ValueError:
            return date_text

    def select_date(root, date_text):
        root.selected_date = date_text
        for date, button in root.date_buttons.items():
            if date == date_text:
                button.configure(bg="#cbd8e1", fg="#17324d")
            else:
                button.configure(bg="#edf2f5", fg="#17324d")
        root.render_hourly_table(date_text)
        curing_status = ratings.overnight_curing_status(
            root.forecast_rows,
            date_text,
            root.work_end_hour,
        )
        root.update_curing_detail(date_text, curing_status)

    def update_curing_detail(root, date_text, status):
        if status == "Warning":
            text = "Concrete curing overnight: Warning. The overnight low is below 32 F."
        elif status == "Watch":
            text = "Concrete curing overnight: Watch. The overnight low is 32 F to below 40 F."
        elif status == "No warning":
            text = "Concrete curing overnight: No warning. The overnight low is 40 F or higher."
        elif status == "Curing overnight forecast unavailable":
            text = "Concrete curing overnight: Curing overnight forecast unavailable for the final forecast day."
        else:
            text = "Concrete curing overnight: Insufficient data."
        root.detail_text.configure(state="normal")
        root.detail_text.delete("1.0", "end")
        root.detail_text.insert("1.0", "{}\n{}".format(date_text, text))
        root.detail_text.configure(state="disabled")

    def render_hourly_table(root, date_text):
        for item in root.table.get_children():
            root.table.delete(item)
        scheduled = ratings.scheduled_hours(
            root.forecast_rows,
            date_text,
            root.work_start_hour,
            root.work_end_hour,
        )
        for row in scheduled:
            timestamp = row["time"]
            hour = timestamp[11:16]
            root.table.insert(
                "",
                "end",
                values=(
                    hour,
                    root.display_number(row["temperature"], "{:.1f}"),
                    root.display_number(row["precipitation_probability"], "{:.0f}"),
                    root.display_number(row["wind_speed"], "{:.1f}"),
                    root.display_number(row["wind_gust"], "{:.1f}"),
                ),
            )

    def display_number(root, value, number_format):
        if not ratings.is_valid_number(value):
            return "Missing"
        return number_format.format(value)

    def show_rating(root, date_text, activity_key):
        root.select_date(date_text)
        scheduled = ratings.scheduled_hours(
            root.forecast_rows,
            date_text,
            root.work_start_hour,
            root.work_end_hour,
        )
        if activity_key == "crane":
            explanation = ratings.crane_explanation(scheduled)
        elif activity_key == "concrete":
            explanation = ratings.concrete_explanation(scheduled)
        else:
            explanation = ratings.roofing_explanation(scheduled)

        root.detail_text.configure(state="normal")
        root.detail_text.delete("1.0", "end")
        root.detail_text.insert(
            "1.0",
            "{} - {}\n{}".format(
                date_text,
                activity_key.title(),
                explanation,
            ),
        )
        root.detail_text.configure(state="disabled")


def main():
    window = tk.Tk()
    SiteCastApp(window)
    window.mainloop()


if __name__ == "__main__":
    main()
