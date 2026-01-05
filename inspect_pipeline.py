
from diffusers import QwenImageLayeredPipeline
import inspect

try:
    pipeline = QwenImageLayeredPipeline.from_pretrained("Qwen/Qwen-Image-Layered")
    print("Pipeline components:", pipeline.components.keys())
    if hasattr(pipeline, "captioner"):
        print("Captioner:", pipeline.captioner)
    if hasattr(pipeline, "text_encoder"):
        print("Text Encoder:", pipeline.text_encoder)
    
    # Check for any recaptioning logic in the call method
    print("Call signature:", inspect.signature(pipeline.__call__))
except Exception as e:
    print(e)
