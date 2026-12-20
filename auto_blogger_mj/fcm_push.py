"""Send free unlimited FCM HTTP v1 web push notifications on new article publish."""

import json
import os
import requests


def send_fcm_push(title: str, post_url: str, image_url: str = "", body: str = "") -> None:
    """Broadcast a web push notification to topic 'all_news' via Firebase HTTP v1 API."""
    raw_sa = (os.environ.get("FIREBASE_SERVICE_ACCOUNT_JSON") or "").strip()
    if not raw_sa or not post_url:
        return
    try:
        from google.oauth2 import service_account
        from google.auth.transport.requests import Request as GoogleAuthRequest

        sa_info = json.loads(raw_sa)
        project_id = (sa_info.get("project_id") or "").strip()
        if not project_id:
            print("[fcm_push] Missing project_id in FIREBASE_SERVICE_ACCOUNT_JSON.")
            return

        creds = service_account.Credentials.from_service_account_info(
            sa_info,
            scopes=["https://www.googleapis.com/auth/firebase.messaging"],
        )
        creds.refresh(GoogleAuthRequest())

        endpoint = f"https://fcm.googleapis.com/v1/projects/{project_id}/messages:send"
        notif_body = (body or "Manthan Jankari पर नई ताज़ा ख़बर पढ़ें").strip()[:160]
        payload = {
            "message": {
                "topic": "all_news",
                "notification": {
                    "title": (title or "Manthan Jankari")[:100],
                    "body": notif_body,
                },
                "webpush": {
                    "fcm_options": {"link": post_url},
                    "notification": {
                        "title": (title or "Manthan Jankari")[:100],
                        "body": notif_body,
                        **({"image": image_url} if image_url else {}),
                    },
                },
                "data": {"url": post_url},
            }
        }
        resp = requests.post(
            endpoint,
            headers={
                "Authorization": f"Bearer {creds.token}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=15,
        )
        print(f"[fcm_push] Sent push ({project_id}): HTTP {resp.status_code}")
    except Exception as exc:
        print(f"[fcm_push] Warning: {exc}")
