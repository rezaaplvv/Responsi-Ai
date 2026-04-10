import streamlit as st
import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
import numpy as np

class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv1 = nn.Conv2d(3, 32, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
        self.conv3 = nn.Conv2d(64, 128, kernel_size=3, padding=1)
        self.pooling = nn.MaxPool2d(2, 2)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.5)
        self.flatten = nn.Flatten()
        self.linear = nn.Linear((128*16*16), 128)
        self.output = nn.Linear(128, 3)

    def forward(self, x):
        x = self.relu(self.pooling(self.conv1(x)))
        x = self.relu(self.pooling(self.conv2(x)))
        x = self.relu(self.pooling(self.conv3(x)))
        x = self.flatten(x)
        x = self.dropout(x)
        x = self.relu(self.linear(x))
        x = self.dropout(x)
        x = self.output(x)
        return x

@st.cache_resource
def load_model():
    model = Net()
    model.load_state_dict(torch.load('model_animal.pth', map_location=torch.device('cpu')))
    model.eval()
    return model

st.set_page_config(page_title="Animal Face Classifier", page_icon="🐾")
st.title("🐾 Animal Face Classifier")
st.write("Upload gambar wajah Kucing, Anjing, atau Hewan Liar untuk diklasifikasi!")

st.sidebar.title("Tentang Proyek")
st.sidebar.info("Model ini dikembangkan menggunakan CNN (PyTorch) untuk tugas UTS Klasifikasi Wajah Hewan.")

model = load_model()
labels = ['Cat', 'Dog', 'Wild']

uploaded_file = st.file_uploader("Pilih gambar...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert('RGB')
    st.image(image, caption='Gambar yang diunggah', use_column_width=True)
   
    transform = transforms.Compose([
        transforms.Resize((128, 128)),
        transforms.ToTensor(),
        transforms.ConvertImageDtype(torch.float)
    ])
    
    input_tensor = transform(image).unsqueeze(0)

    with st.spinner('Menganalisis gambar...'):
        with torch.no_grad():
            output = model(input_tensor)
            prediction = torch.argmax(output, axis=1).item()
            confidences = torch.nn.functional.softmax(output, dim=1)[0]
            
        st.success(f"Hasil Prediksi: **{labels[prediction]}**")
        st.write(f"Tingkat Keyakinan: {confidences[prediction]*100:.2f}%")