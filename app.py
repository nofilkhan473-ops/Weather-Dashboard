import gradio as gr
import requests
import os # This is the crucial change for Hugging Face!

def get_weather(city):
    # Get API key from Hugging Face secrets (environment variables)
    api_key = os.environ.get('WEATHERAPI_API_KEY') 
    
    if not api_key:
        return "Error: API key not found in Hugging Face Secrets. Please go to Settings > Variables and secrets to add it.", "", "", ""

    # WeatherAPI.com current weather endpoint
    base_url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

    try:
        response = requests.get(base_url)
        data = response.json()

        if "error" in data:
            error_message = data['error'].get('message', 'Unknown error from API').capitalize()
            return f"Error: {error_message}", "", "", ""

        # Extracting the data
        temp = f"{data['current']['temp_c']} °C"
        humidity = f"{data['current']['humidity']}%"
        desc = data['current']['condition']['text'].capitalize()

        # Convert wind
        wind_kph = data['current']['wind_kph']
        wind_mps = wind_kph * 0.277778
        wind = f"{wind_mps:.2f} m/s"

        return temp, humidity, desc, wind

    except Exception as e:
        return f"An error occurred: {e}", "", "", ""

# Building the Gradio UI
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🌤️ Real-Time Weather Dashboard")
    gr.Markdown("Enter a city name to instantly fetch current weather conditions.")

    with gr.Row():
        with gr.Column(scale=1):
            city_input = gr.Textbox(label="City Name", placeholder="e.g., Lahore, London, Tokyo")
            submit_btn = gr.Button("Get Weather", variant="primary")

    with gr.Row():
        temp_output = gr.Textbox(label="Temperature", interactive=False)
        hum_output = gr.Textbox(label="Humidity", interactive=False)

    with gr.Row():
        desc_output = gr.Textbox(label="Weather Description", interactive=False)
        wind_output = gr.Textbox(label="Wind Speed", interactive=False)

    submit_btn.click(
        fn=get_weather,
        inputs=city_input,
        outputs=[temp_output, hum_output, desc_output, wind_output]
    )

if __name__ == "__main__":
    demo.launch()
