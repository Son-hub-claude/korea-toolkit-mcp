# packages: gradio
# task: Gradio web demo
import gradio as gr


def greet(name, excited, times):
    message = f"Hello, {name}" + ("!" if excited else ".")
    return " ".join([message] * int(times)), len(message)


def stats(text):
    words = text.split()
    return {"words": len(words), "chars": len(text)}


with gr.Blocks(title="Demo") as demo:
    gr.Markdown("# Greeting app")
    with gr.Tab("Greet"):
        with gr.Row():
            name = gr.Textbox(label="Name")
            excited = gr.Checkbox(label="Excited")
            times = gr.Slider(1, 5, value=1, step=1, label="Repeat")
        out = gr.Textbox(label="Greeting")
        length = gr.Number(label="Length")
        gr.Button("Greet", variant="primary").click(greet, [name, excited, times], [out, length],
                                                    api_name="greet")
    with gr.Tab("Stats"):
        text = gr.Textbox(lines=3)
        result = gr.JSON()
        text.change(stats, text, result)
    gr.Examples([["Ann", True, 2]], [name, excited, times])

demo.queue()
demo.launch(server_name="127.0.0.1", prevent_thread_lock=True, share=False)
print(greet("Sam", True, 2))
print(stats("one two three"))
print("running at", demo.local_url)
demo.close()
