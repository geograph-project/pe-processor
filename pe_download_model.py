import sys
import core.vision_encoder.pe as pe

# Geograph expects the encoded embeddings in little endian format. If using a diffente system please contact us about how to provide data
assert(sys.byteorder == 'little')

perception_model_name = 'PE-Core-B16-224' # Using the model name from the example

########################################

print(f"Downloading and caching model: {perception_model_name}")

model = pe.CLIP.from_config(perception_model_name, pretrained=True)  # Downloads from HF

print('Finished')
