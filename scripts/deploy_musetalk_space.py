import os
import sys
from gradio_client import Client

def main():
    token = os.environ.get("HF_TOKEN", "").strip()
    if not token:
        raise SystemExit("Missing HF_TOKEN. Add a Hugging Face write token to GitHub Actions secrets.")

    from huggingface_hub import HfApi
    username = HfApi(token=token).whoami()["name"]
    space_slug = f"{username}/worldlope-musetalk"
    print("Creating or updating your public MuseTalk 1.5 ZeroGPU Space...")
    try:
        client = Client.duplicate(
            "henrybit/musetalk-1-5",
            to_id=space_slug,
            hf_token=token,
            private=False,
            hardware="zero-gpu",
            verbose=True,
        )
    except TypeError:
        # Compatibility with older gradio_client releases.
        client = Client.duplicate(
            "henrybit/musetalk-1-5",
            to_id=space_slug,
            token=token,
            private=False,
            hardware="zero-gpu",
            verbose=True,
        )

    try:
        client.view_api()
    finally:
        client.close()

    print("WORLDLOPE_MUSETALK_SPACE_READY")
    print("Space slug:", space_slug)
    print("The Space is public and configured for ZeroGPU. Do not upload private or sensitive media.")
    print("First startup downloads the model weights and may take several minutes.")

if __name__ == "__main__":
    main()
