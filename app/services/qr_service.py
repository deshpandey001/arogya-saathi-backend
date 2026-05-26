import uuid
import qrcode
import os


class QRService:

    def generate_qr(
        self,
        health_id
    ):

        token = health_id

        doctor_url = (
            f"http://127.0.0.1:8000/doctor-view/"
            f"{health_id}"
        )

        os.makedirs("qrcodes", exist_ok=True)

        qr_path = f"qrcodes/{token}.png"

        qr = qrcode.make(doctor_url)

        qr.save(qr_path)

        return {
            "token": token,
            "qr_path": f"/qrcodes/{token}.png",
            "qr_url": f"http://127.0.0.1:8000/qrcodes/{token}.png",
            "doctor_url": doctor_url
        }