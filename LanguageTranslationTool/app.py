import gradio as gr
from translator import translate_text, generate_audio, LANGUAGES


def translate(text, source, target):

    translated, _ = translate_text(text, source, target)

    if translated.startswith("Error") or translated == "Please enter some text.":
        return translated, None

    audio = generate_audio(translated, target)

    return translated, audio


def swap_languages(source, target):
    return target, source


with gr.Blocks(theme=gr.themes.Soft()) as app:

    gr.Markdown(
        """
# 🌍 AI Language Translation Tool

### 

Translate text into multiple languages and hear the translated speech.

---
"""
    )

    with gr.Row():

        source = gr.Dropdown(
            list(LANGUAGES.keys()),
            value="English",
            label="Source Language"
        )

        target = gr.Dropdown(
            list(LANGUAGES.keys()),
            value="Urdu",
            label="Target Language"
        )

    swap_btn = gr.Button("🔄 Swap Languages")

    input_text = gr.Textbox(
        label="Input Text",
        lines=7,
        placeholder="Enter your text..."
    )

    with gr.Row():

        translate_btn = gr.Button(
            "🚀 Translate",
            variant="primary"
        )

        clear_btn = gr.Button("🗑 Clear")

    output = gr.Textbox(
        label="Translated Text",
        lines=7
    )

    audio = gr.Audio(
        label="🔊 Listen",
        type="filepath"
    )

    translate_btn.click(
        translate,
        inputs=[
            input_text,
            source,
            target
        ],
        outputs=[
            output,
            audio
        ]
    )

    swap_btn.click(
        swap_languages,
        inputs=[
            source,
            target
        ],
        outputs=[
            source,
            target
        ]
    )

    clear_btn.click(
        lambda: ("", None),
        outputs=[
            output,
            audio
        ]
    )

    gr.Markdown(
        """
---

### 👨‍💻 Developed by Abdullah Shehzad

"""
    )

app.launch()