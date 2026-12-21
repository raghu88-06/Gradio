import gradio as gr
gr.close_all()

def get_details(name, age, preference, hobbies):
    hobby_list = hobbies or []
    return (
        f"Name: {name}\n"
        f"Age: {age}\n"
        f"Subject Preference: {preference}\n"
        f"Hobbies: {', '.join(hobby_list)}"
    )

demo = gr.Interface(
    fn=get_details,
    inputs=[
        gr.Textbox(label="Name:"),
        gr.Slider(label="Age:"),
        gr.Radio(label="Subject Preference:", choices=["C", "C#", "Java", "Python"]),
        gr.CheckboxGroup(label="Hobbies:", choices=["Painting", "Singing", "Reading", "Gaming"]),
    ],
    outputs=[gr.Textbox()],
)
demo.launch()
