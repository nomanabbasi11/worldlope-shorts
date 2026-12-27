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
    try:
        api.duplicate_repo(
            from_id="henrybit/musetalk-1-5",
            to_id=space_id,
            repo_type="space",
            private=False,
            token=token,
            space_hardware="zero-a10g",
            exist_ok=True,
        )
    except Exception as exc:
        message = str(exc)
        if "403" in message or "not allowed" in message.lower() or "permission" in message.lower():
            raise SystemExit(
                "Hugging Face rejected ZeroGPU hardware for this account. "
                "ZeroGPU Space creation currently requires an eligible paid plan "
                "or an approved community GPU grant. No paid hardware was purchased. "
                "Apply for a GPU grant or use an already-running public ZeroGPU Space."
            ) from exc
        raise

    client = Client(space_id, hf_token=token, verbose=True)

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
        "ZeroGPU is shared, quota-limited compute. Availability depends on the "
        "account's eligibility and the visitor's remaining quota; do not assume "
        "it can generate 10 Shorts per day."
    )


if __name__ == "__main__":
    main()
