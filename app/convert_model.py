
import json
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

original_model = BASE_DIR / "models" / "cnn_model.keras"
converted_model = BASE_DIR / "models" / "cnn_model_tf215.keras"


def fix_config(obj):

    if isinstance(obj, dict):

        # Fix Keras 3 DTypePolicy configuration
        if (
            obj.get("class_name") == "DTypePolicy"
            and isinstance(obj.get("config"), dict)
        ):
            return obj["config"]["name"]

        # Fix InputLayer configuration
        if obj.get("class_name") == "InputLayer":
            config = obj.get("config", {})

            if "batch_shape" in config:
                config["batch_input_shape"] = config.pop("batch_shape")

        # Recursively process nested configurations
        for key, value in list(obj.items()):
            obj[key] = fix_config(value)

    elif isinstance(obj, list):
        return [fix_config(item) for item in obj]

    return obj


with zipfile.ZipFile(original_model, "r") as source:

    config = json.loads(source.read("config.json"))

    config = fix_config(config)

    with zipfile.ZipFile(converted_model, "w") as destination:

        for item in source.infolist():

            content = source.read(item.filename)

            if item.filename == "config.json":
                content = json.dumps(config).encode("utf-8")

            destination.writestr(item, content)


print("Model compatibility conversion completed!")
print("Original model preserved.")
print("Converted model:", converted_model)
