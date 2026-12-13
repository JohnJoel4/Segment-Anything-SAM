import torch, gradio as gr, numpy as np
from transformers import SamModel, SamProcessor
from PIL import Image
device = "cuda" if torch.cuda.is_available() else "cpu"
processor = SamProcessor.from_pretrained("facebook/sam-vit-base")
model = SamModel.from_pretrained("facebook/sam-vit-base").to(device).eval()
def segment(image, x, y):
    if image is None: return None
    image = image.convert("RGB"); w,h = image.size
    point = [int(max(0,min(w-1,x))), int(max(0,min(h-1,y)))]
    inputs = processor(images=image, input_points=[[[point]]], return_tensors="pt").to(device)
    with torch.inference_mode(): out = model(**inputs)
    masks = processor.image_processor.post_process_masks(out.pred_masks.cpu(), inputs["original_sizes"].cpu(), inputs["reshaped_input_sizes"].cpu())
    mask = masks[0][0][0].numpy() > 0
    overlay = np.array(image).copy(); overlay[mask] = (0.55*overlay[mask] + 0.45*np.array([0,255,120])).astype("uint8")
    return Image.fromarray(overlay)
with gr.Blocks() as demo:
    gr.Markdown("# Segment Anything — point-prompted segmentation")
    image = gr.Image(type="pil")
    with gr.Row():
        x = gr.Number(value=450, label="Point X"); y = gr.Number(value=300, label="Point Y")
    btn = gr.Button("Segment"); out = gr.Image()
    btn.click(segment, [image,x,y], out)
demo.launch()
