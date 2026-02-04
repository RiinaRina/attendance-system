import cv2
import numpy as np
import insightface

_face_model = None


def get_face_model():
    global _face_model
    if _face_model is None:
        model = insightface.app.FaceAnalysis(name="buffalo_l")
        model.prepare(ctx_id=-1)  # CPU
        _face_model = model
    return _face_model


def extract_embedding(image_bytes):
    try:
        img_np = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(img_np, cv2.IMREAD_COLOR)

        if img is None:
            print("DEBUG: img decode failed")
            return None

        model = get_face_model()
        faces = model.get(img)

        if faces is None or len(faces) == 0:
            print("DEBUG: InsightFace did not detect any face")
            return None

        # Lấy khuôn mặt lớn nhất -> ổn định hơn
        face = max(faces, key=lambda f: f.bbox[2] * f.bbox[3])

        return face.embedding.tolist()

    except Exception as e:
        print("INSIGHTFACE ERROR:", e)
        return None
