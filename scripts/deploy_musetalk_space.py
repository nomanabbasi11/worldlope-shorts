import os
from gradio_client import Client
from huggingface_hub import HfApi


def main():
    token = os.environ.get("HF_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "Missing HF_TOKEN. Add a Hugging Face write token to GitHub Actions secrets."
        )

    api = HfApi(token=token)
    username = api.whoami()["name"]
    space_id = f"{username}/worldlope-musetalk"

    print("Duplicating the public MuseTalk 1.5 ZeroGPU Space:", space_id)
    # Do not override hardware: Client.duplicate inherits the source Space's
    # configured ZeroGPU hardware. The Gradio client has no 'zero-a10g'
    # hardware tier; requesting one would make deployment fail or ask for billing.
    client = Client.duplicate(
        "henrybit/musetalk-1-5",
        to_id=space_id,
        token=token,
        private=False,
        verbose=True,
    )

    try:
        print("Checking MuseTalk Gradio API...")
        client.view_api()
    finally:
        client.close()

    print("WORLDLOPE_MUSETALK_SPACE_READY")
    print("Space ID:", space_id)
    print("Space URL:", f"https://huggingface.co/spaces/{space_id}")
    print("The Space is public. Do not upload private or sensitive media.")
    print(
        "Hugging Face Free ZeroGPU quota is 5 GPU minutes per rolling 24 hours; "
        "this is suitable for a limited test, not 10 daily Shorts."
    )


if __name__ == "__main__":
    main()
