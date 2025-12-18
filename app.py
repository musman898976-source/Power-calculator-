import gradio as gr

def pump_power(flow_rate, head, density, gravity, efficiency):
    try:
        flow_rate = float(flow_rate)
        head = float(head)
        density = float(density)
        gravity = float(gravity)
        efficiency = float(efficiency)
        
        if efficiency == 0:
            return "Efficiency cannot be zero."
        
        power = (density * gravity * flow_rate * head) / efficiency
        return f"Required Pump Power: {power:.2f} Watts"
    except:
        return "Please enter valid numeric values."

with gr.Blocks() as demo:
    gr.Markdown("# Pump Power Calculator")
    gr.Markdown("Enter the values below to calculate pump power.")

    flow = gr.Textbox(label="Flow Rate (m³/s)")
    head = gr.Textbox(label="Head (m)")
    density = gr.Textbox(label="Density (kg/m³)", value="1000")
    gravity = gr.Textbox(label="Gravity (m/s²)", value="9.81")
    efficiency = gr.Textbox(label="Efficiency (0-1)", value="0.75")

    output = gr.Textbox(label="Pump Power (Watts)")

    calc_btn = gr.Button("Calculate")
    calc_btn.click(pump_power, [flow, head, density, gravity, efficiency], output)

if __name__ == "__main__":
    demo.launch()
