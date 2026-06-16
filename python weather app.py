from tkinter import *
from tkinter import ttk
import requests
import datetime
import time
import random
from math import sin, cos, radians

# Color scheme - Glass theme
PRIMARY_COLOR = "#0288D1"  # Blue
GLASS_COLOR = "#7EC8E3"  # Light blue for glass effect
ACCENT_COLOR = "#29B6F6"  # Light blue highlight
TEXT_COLOR = "#FFFFFF"  # White text
BG_COLOR = "#051C2C"  # Dark blue background
SECONDARY_BG = "#072d49"  # Slightly lighter blue
ERROR_COLOR = "#FF5252"  # Red
SUCCESS_COLOR = "#66BB6A"  # Green

def get_weather_data(city_name):
    try:
        api_key = "3d21c3e2c287b45f90b5c74753134477"
        response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}")
        
        if response.status_code == 200:
            return response.json()
        else:
            return None
    except requests.exceptions.RequestException:
        return None

def create_gradient_frame(parent, color1, color2, height=50, width=300):
    """Create a canvas with a vertical gradient"""
    canvas = Canvas(parent, height=height, width=width, highlightthickness=0)
    
    # Create gradient
    for i in range(height):
        # Calculate color for this line
        r1, g1, b1 = parent.winfo_rgb(color1)
        r2, g2, b2 = parent.winfo_rgb(color2)
        
        # Convert to 0-255 range
        r1, g1, b1 = r1 // 256, g1 // 256, b1 // 256
        r2, g2, b2 = r2 // 256, g2 // 256, b2 // 256
        
        # Calculate intermediate color
        ratio = i / height
        r = int(r1 * (1 - ratio) + r2 * ratio)
        g = int(g1 * (1 - ratio) + g2 * ratio)
        b = int(b1 * (1 - ratio) + b2 * ratio)
        
        # Convert to hex
        hex_color = f'#{r:02x}{g:02x}{b:02x}'
        
        # Draw line
        canvas.create_line(0, i, width, i, fill=hex_color)
    
    return canvas

def create_glass_effect_frame(parent, bg):
    """Create a frame with glass effect"""
    frame = Frame(parent, bg=bg)

    # Add a subtle border
    frame.config(bd=1, relief=GROOVE, highlightbackground=GLASS_COLOR, highlightthickness=1)

    return frame

def update_weather_info():
    selected_city = city_entry.get()
    
    if selected_city:
        # Show loading indicator
        status_label.config(text="Fetching weather data...", fg=ACCENT_COLOR)
        root.update()
        
        # Fetch weather data
        weather_data = get_weather_data(selected_city)
        
        if weather_data:
            try:
                # Update city and country
                location_label.config(text=f"{weather_data['name']}, {weather_data['sys']['country']}")
                
                # Update date and time
                current_time = time.strftime('%I:%M %p')
                current_date = datetime.datetime.now().strftime("%A, %d %B %Y")
                datetime_label.config(text=f"{current_date}\n{current_time}")
                
                # Update weather condition
                weather_condition = weather_data["weather"][0]["main"]
                condition_label.config(text=weather_condition)
                
                # Update weather icon with emoji based on condition
                weather_id = weather_data["weather"][0]["id"]
                weather_icon = get_weather_emoji(weather_id)
                weather_emoji_label.config(text=weather_icon)
                
                # Update weather description
                description_label.config(text=weather_data["weather"][0]["description"].capitalize())
                
                # Update temperature
                temp_celsius = round(weather_data["main"]["temp"] - 273.15, 1)
                temperature_label.config(text=f"{temp_celsius}°C")
                
                # Update feels like
                feels_like = round(weather_data["main"]["feels_like"] - 273.15, 1)
                feels_like_label.config(text=f"Feels like: {feels_like}°C")
                
                # Update additional weather information
                humidity_value.config(text=f"{weather_data['main']['humidity']}%")
                pressure_value.config(text=f"{weather_data['main']['pressure']} hPa")
                wind_value.config(text=f"{weather_data['wind']['speed']} m/s")
                try:
                    visibility_km = weather_data['visibility'] / 1000
                    visibility_value.config(text=f"{visibility_km} km")
                except KeyError:
                    visibility_value.config(text="N/A")
                
                # Update sunrise and sunset times
                sunrise_timestamp = weather_data['sys']['sunrise']
                sunset_timestamp = weather_data['sys']['sunset']
                sunrise_time = datetime.datetime.fromtimestamp(sunrise_timestamp).strftime('%I:%M %p')
                sunset_time = datetime.datetime.fromtimestamp(sunset_timestamp).strftime('%I:%M %p')
                sunrise_value.config(text=sunrise_time)
                sunset_value.config(text=sunset_time)
                
                # Show success message
                status_label.config(text="Weather updated successfully", fg=SUCCESS_COLOR)
                
                # Show weather frame
                weather_frame.pack(pady=15, padx=20, fill="both", expand=True)
                
                # Update background color based on temperature (cold = more blue, hot = more red)
                temp_factor = min(1.0, max(0.0, (temp_celsius + 10) / 40))  # -10°C to 30°C range
                bg_r = int(5 + (30 * temp_factor))
                bg_g = int(28 + (10 * temp_factor))
                bg_b = int(44 - (10 * temp_factor))
                new_bg = f"#{bg_r:02x}{bg_g:02x}{bg_b:02x}"
                root.configure(bg=new_bg)
                
                # Animate weather frame appearance
                for i in range(10):
                    alpha = i / 10
                    weather_frame.config(bg=f"#{int(7 * alpha):02x}{int(125 * alpha):02x}{int(160 * alpha):02x}")
                    root.update()
                    time.sleep(0.01)
                
            except KeyError as e:
                status_label.config(text=f"Error parsing weather data: {e}", fg=ERROR_COLOR)
        else:
            status_label.config(text="City not found or network error", fg=ERROR_COLOR)
    else:
        status_label.config(text="Please enter a city name", fg=ERROR_COLOR)

def get_weather_emoji(weather_id):
    """Return an emoji based on weather condition ID"""
    # Thunderstorm
    if 200 <= weather_id < 300:
        return "⛈️"
    # Drizzle
    elif 300 <= weather_id < 400:
        return "🌧️"
    # Rain
    elif 500 <= weather_id < 600:
        return "🌧️"
    # Snow
    elif 600 <= weather_id < 700:
        return "❄️"
    # Atmosphere (fog, mist, etc)
    elif 700 <= weather_id < 800:
        return "🌫️"
    # Clear
    elif weather_id == 800:
        return "☀️"
    # Clouds
    elif 801 <= weather_id < 900:
        return "☁️"
    # Extreme
    else:
        return "🌪️"

def create_rounded_button(parent, text, command):
    """Create a button with rounded corners and glass effect"""
    button = Button(parent, text=text, font=("Montserrat", 12, "bold"), 
                   bg=GLASS_COLOR, fg=TEXT_COLOR, bd=0, padx=15, pady=5,
                   activebackground=ACCENT_COLOR, activeforeground=TEXT_COLOR,
                   cursor="hand2", command=command, relief=RIDGE)
    return button

def on_enter(event):
    """Change button color on hover"""
    event.widget.config(bg=ACCENT_COLOR)

def on_leave(event):
    """Change button color back to normal"""
    event.widget.config(bg=GLASS_COLOR)

def create_water_drop_label():
    """Create a label with water drop animation"""
    drops = []
    
    def animate():
        nonlocal drops
        canvas.delete("all")
        
        # Draw background
        canvas.create_rectangle(0, 0, 700, 70, fill=PRIMARY_COLOR, outline="")
        
        # Create new drops
        if len(drops) < 20 and random.random() < 0.1:
            drops.append({
                'x': random.randint(0, 700),
                'y': random.randint(-10, 0),
                'size': random.randint(5, 15),
                'speed': random.randint(1, 3)
            })
        
        # Draw and update drops
        new_drops = []
        for drop in drops:
            x, y = drop['x'], drop['y']
            size = drop['size']
            
            # Draw drop
            canvas.create_oval(x-size, y-size, x+size, y+size, 
                              fill="#a0d8f8", outline="#7EC8E3")
            
            # Update position
            drop['y'] += drop['speed']
            
            # Keep if still on screen
            if drop['y'] < 75:
                new_drops.append(drop)
        
        drops = new_drops
        
        # Draw title
        canvas.create_text(350, 35, text="Raindrop Weather", 
                          font=("Montserrat", 28, "bold"), fill=TEXT_COLOR)
        
        canvas.after(50, animate)
    
    canvas = Canvas(root, width=700, height=70, bg=PRIMARY_COLOR, highlightthickness=0)
    
    # Start animation
    animate()
    
    return canvas

# Create main window
root = Tk()
root.title("Raindrop Weather")
root.geometry("700x700")
root.configure(bg=BG_COLOR)
root.resizable(False, False)

# Try to set font, with fallback options
try:
    root.option_add("*Font", "Montserrat 12")
except:
    try:
        root.option_add("*Font", "Arial 12")
    except:
        pass  # Default system font will be used

# App header with water drops
header_canvas = create_water_drop_label()
header_canvas.pack(fill="x")

# Search section
search_frame = create_glass_effect_frame(root, bg=SECONDARY_BG)
search_frame.pack(pady=20, padx=20, fill="x")

search_label = Label(search_frame, text="Enter City Name:", font=("Montserrat", 14), 
                    bg=SECONDARY_BG, fg=TEXT_COLOR)
search_label.pack(side=LEFT, padx=10, pady=10)

city_entry = Entry(search_frame, font=("Montserrat", 14), width=25, bd=0, relief=FLAT,
                  highlightthickness=1, highlightbackground=GLASS_COLOR, 
                  highlightcolor=ACCENT_COLOR, bg=SECONDARY_BG, fg=TEXT_COLOR,
                  insertbackground=TEXT_COLOR)
city_entry.pack(side=LEFT, padx=10, pady=10)
city_entry.focus()

# Bind Enter key to update_weather_info function
city_entry.bind("<Return>", lambda event: update_weather_info())

search_button = create_rounded_button(search_frame, "Get Weather", update_weather_info)
search_button.pack(side=LEFT, padx=10, pady=10)
search_button.bind("<Enter>", on_enter)
search_button.bind("<Leave>", on_leave)

# Status label
status_label = Label(root, text="Enter a city name and press Get Weather or Enter", 
                    font=("Montserrat", 10), bg=BG_COLOR, fg=TEXT_COLOR)
status_label.pack(pady=5)

# Weather display frame (initially hidden) - Glass effect
weather_frame = create_glass_effect_frame(root, bg=GLASS_COLOR)

# Location and time section
location_frame = Frame(weather_frame, bg=GLASS_COLOR)
location_frame.pack(fill="x", pady=10)

location_label = Label(location_frame, text="City, Country", font=("Montserrat", 22, "bold"), 
                      bg=GLASS_COLOR, fg=TEXT_COLOR)
location_label.pack()

datetime_label = Label(location_frame, text="Day, Date\nTime", font=("Montserrat", 12), 
                      bg=GLASS_COLOR, fg=TEXT_COLOR)
datetime_label.pack()

# Main weather info section
main_weather_frame = Frame(weather_frame, bg=GLASS_COLOR)
main_weather_frame.pack(fill="x", pady=15)

# Left side - temperature
temp_frame = Frame(main_weather_frame, bg=GLASS_COLOR)
temp_frame.pack(side=LEFT, expand=True)

temperature_label = Label(temp_frame, text="--°C", font=("Montserrat", 46, "bold"), 
                        bg=GLASS_COLOR, fg=TEXT_COLOR)
temperature_label.pack(pady=5)

feels_like_label = Label(temp_frame, text="Feels like: --°C", font=("Montserrat", 14), 
                       bg=GLASS_COLOR, fg=TEXT_COLOR)
feels_like_label.pack()

# Right side - weather condition
weather_condition_frame = Frame(main_weather_frame, bg=GLASS_COLOR)
weather_condition_frame.pack(side=RIGHT, expand=True)

# Weather emoji
weather_emoji_label = Label(weather_condition_frame, text="--", font=("Segoe UI Emoji", 46), 
                          bg=GLASS_COLOR, fg=TEXT_COLOR)
weather_emoji_label.pack(pady=5)

condition_label = Label(weather_condition_frame, text="--", font=("Montserrat", 20, "bold"), 
                       bg=GLASS_COLOR, fg=TEXT_COLOR)
condition_label.pack()

description_label = Label(weather_condition_frame, text="--", font=("Montserrat", 14), 
                         bg=GLASS_COLOR, fg=TEXT_COLOR)
description_label.pack()

# Separator - glowing line
separator_canvas = Canvas(weather_frame, height=2, bg=GLASS_COLOR, highlightthickness=0)
separator_canvas.pack(fill="x", padx=20, pady=15)
separator_canvas.create_line(20, 1, 680, 1, fill=TEXT_COLOR, width=2)

# Additional weather details - Glass panels
details_frame = Frame(weather_frame, bg=GLASS_COLOR)
details_frame.pack(fill="both", expand=True, pady=10)

# Create mini glass panels for each detail section
# Left panel
left_panel = create_glass_effect_frame(details_frame, GLASS_COLOR)
left_panel.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

humidity_label = Label(left_panel, text="Humidity:", font=("Montserrat", 12, "bold"), 
                      bg=GLASS_COLOR, fg=TEXT_COLOR)
humidity_label.grid(row=0, column=0, sticky="w", padx=15, pady=8)

pressure_label = Label(left_panel, text="Pressure:", font=("Montserrat", 12, "bold"), 
                      bg=GLASS_COLOR, fg=TEXT_COLOR)
pressure_label.grid(row=1, column=0, sticky="w", padx=15, pady=8)

wind_label = Label(left_panel, text="Wind:", font=("Montserrat", 12, "bold"), 
                  bg=GLASS_COLOR, fg=TEXT_COLOR)
wind_label.grid(row=2, column=0, sticky="w", padx=15, pady=8)

humidity_value = Label(left_panel, text="--", font=("Montserrat", 12), 
                      bg=GLASS_COLOR, fg=TEXT_COLOR)
humidity_value.grid(row=0, column=1, sticky="w", padx=10, pady=8)

pressure_value = Label(left_panel, text="--", font=("Montserrat", 12), 
                      bg=GLASS_COLOR, fg=TEXT_COLOR)
pressure_value.grid(row=1, column=1, sticky="w", padx=10, pady=8)

wind_value = Label(left_panel, text="--", font=("Montserrat", 12), 
                  bg=GLASS_COLOR, fg=TEXT_COLOR)
wind_value.grid(row=2, column=1, sticky="w", padx=10, pady=8)

# Right panel
right_panel = create_glass_effect_frame(details_frame, GLASS_COLOR)
right_panel.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

visibility_label = Label(right_panel, text="Visibility:", font=("Montserrat", 12, "bold"), 
                        bg=GLASS_COLOR, fg=TEXT_COLOR)
visibility_label.grid(row=0, column=0, sticky="w", padx=15, pady=8)

sunrise_label = Label(right_panel, text="Sunrise:", font=("Montserrat", 12, "bold"), 
                     bg=GLASS_COLOR, fg=TEXT_COLOR)
sunrise_label.grid(row=1, column=0, sticky="w", padx=15, pady=8)

sunset_label = Label(right_panel, text="Sunset:", font=("Montserrat", 12, "bold"), 
                    bg=GLASS_COLOR, fg=TEXT_COLOR)
sunset_label.grid(row=2, column=0, sticky="w", padx=15, pady=8)

visibility_value = Label(right_panel, text="--", font=("Montserrat", 12), 
                        bg=GLASS_COLOR, fg=TEXT_COLOR)
visibility_value.grid(row=0, column=1, sticky="w", padx=10, pady=8)

sunrise_value = Label(right_panel, text="--", font=("Montserrat", 12), 
                     bg=GLASS_COLOR, fg=TEXT_COLOR)
sunrise_value.grid(row=1, column=1, sticky="w", padx=10, pady=8)

sunset_value = Label(right_panel, text="--", font=("Montserrat", 12), 
                    bg=GLASS_COLOR, fg=TEXT_COLOR)
sunset_value.grid(row=2, column=1, sticky="w", padx=10, pady=8)

# Configure grid weights
details_frame.columnconfigure(0, weight=1)
details_frame.columnconfigure(1, weight=1)

# Footer with glass effect
footer_frame = create_glass_effect_frame(root, bg=PRIMARY_COLOR)
footer_frame.pack(side=BOTTOM, fill="x")

footer_label = Label(footer_frame, text="© 2025 Raindrop Weather App", 
                    fg=TEXT_COLOR, bg=PRIMARY_COLOR, font=("Montserrat", 10))
footer_label.pack(pady=8)

# Make the weather frame initially hidden
weather_frame.pack_forget()

# Create raindrops animation function for background
def animate_raindrops():
    """Create raindrop animation in the background"""
    drops = []
    
    def create_drop():
        x = random.randint(0, 700)
        y = random.randint(-50, -10)
        speed = random.uniform(1.5, 4.0)
        size = random.randint(1, 3)
        drops.append({'x': x, 'y': y, 'speed': speed, 'size': size})
    
    def move_drops():
        canvas.delete("raindrop")
        
        for drop in drops[:]:
            drop['y'] += drop['speed']
            
            # Draw raindrop
            canvas.create_oval(
                drop['x'] - drop['size'], 
                drop['y'] - drop['size'] * 3,
                drop['x'] + drop['size'], 
                drop['y'] + drop['size'],
                fill="#a0d8f8", outline="", tags="raindrop"
            )
            
            # Remove drops that are offscreen
            if drop['y'] > 700:
                drops.remove(drop)
        
        # Add new drops
        if random.random() < 0.3 and len(drops) < 100:
            create_drop()
        
        canvas.after(30, move_drops)
    
    # Create canvas behind everything
    canvas = Canvas(root, width=700, height=700, highlightthickness=0)
    canvas.place(x=0, y=0, relwidth=1, relheight=1)
    
    # Lower the canvas to be behind all other widgets
    root.tk.call('lower', canvas._w)
    
    # Set the background color
    canvas.configure(bg=BG_COLOR)
    
    # Start animation
    for _ in range(20):
        create_drop()
    
    move_drops()

# Start rain animation in the background
animate_raindrops()

# Start the application
root.mainloop()