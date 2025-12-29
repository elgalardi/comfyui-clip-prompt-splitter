class CLIPPromptSplitter5:
    """
    CLIP Prompt Splitter
    - Caja de texto multiline
    - Cada ENTER separa el prompt
    - Hasta 5 salidas de CONDITIONING
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "clip": ("CLIP",),
                "prompt": ("STRING", {
                    "multiline": True,
                    "default": ""
                }),
            }
        }

    RETURN_TYPES = (
        "CONDITIONING",
        "CONDITIONING",
        "CONDITIONING",
        "CONDITIONING",
        "CONDITIONING",
    )

    RETURN_NAMES = (
        "out_1",
        "out_2",
        "out_3",
        "out_4",
        "out_5",
    )

    FUNCTION = "split_and_encode"
    CATEGORY = "conditioning"

    def split_and_encode(self, clip, prompt):
        # Separar por ENTER y limpiar líneas vacías
        lines = [line.strip() for line in prompt.splitlines() if line.strip()]

        # Asegurar exactamente 5 salidas
        while len(lines) < 5:
            lines.append("")

        lines = lines[:5]

        outputs = []

        for text in lines:
            # Encode CLIP
            encoded = clip.encode(text)

            # Normalizar a formato CONDITIONING
            if isinstance(encoded, list):
                conditioning = encoded
            else:
                conditioning = [(encoded, {})]

            outputs.append(conditioning)

        return tuple(outputs)


# ===============================
# REGISTRO DEL NODO EN COMFYUI
# ===============================

NODE_CLASS_MAPPINGS = {
    "CLIPPromptSplitter5": CLIPPromptSplitter5
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "CLIPPromptSplitter5": "CLIP Prompt Splitter (5 lines)"
}
