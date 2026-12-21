import gradio as gr
gr.close_all()

def get_details(name, age, preference, hobbies, profile_pic):
    hobby_list = hobbies or []
    summary = (
        f"Name: {name}\n"
        f"Age: {age}\n"
        f"Subject Preference: {preference}\n"
        f"Hobbies: {', '.join(hobby_list)}"
    )
    return profile_pic, summary

demo = gr.Interface(
    fn=get_details,
    inputs=[
        gr.Textbox(label="Name:"),
        gr.Slider(label="Age:"),
        gr.Radio(label="Subject Preference:", choices=["C", "C#", "Java", "Python"]),
        gr.CheckboxGroup(label="Hobbies:", choices=["Painting", "Singing", "Reading", "Gaming"]),
        gr.Image(label="Profile pic", type="pil"),
    ],
    outputs=[gr.Image(type="pil"), gr.Textbox()],
)
demo.launch()
