pip install python-docx
from docx import Document
from google.colab import files
uploaded = files.upload()

# Upload the file
filename = next(iter(uploaded))  # gets the uploaded filename

def replace_full_name_sentence(file_path, target_sentence, replacement_sentence, output_path):
    doc = Document(file_path)  # This opens the Word file correctly

    for para in doc.paragraphs:
        if target_sentence in para.text:
            para.text = para.text.replace(target_sentence, replacement_sentence)

    doc.save(output_path)

# Run the function using the uploaded filename
replace_full_name_sentence(
    filename,
    target text ,
    replacement text,
    new file name"
)

# Download the result
files.download(new file name)
