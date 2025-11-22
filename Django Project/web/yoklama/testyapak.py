import cv2
import numpy as np
from django.db import connection
from PIL import Image, UnidentifiedImageError
import io

def run_face_recognition():
    # Kamera başlatılıyor
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Kamera açılamadı. Lütfen cihazınızı kontrol edin.")
        return None

    print("Kamera başarıyla açıldı. Görüntü alınıyor...")

    # Yüz algılama için Cascade yükle
    face_default = cv2.CascadeClassifier(
        r'C:\Users\pc\Desktop\Django Project\web\static\pages\algoritma.xml\haarcascade_frontalface_default (5).xml'
    )

    try:
        recognizer = cv2.face.LBPHFaceRecognizer_create()
    except AttributeError:
        print("LBPHFaceRecognizer_create mevcut değil. Lütfen opencv-contrib-python paketini yükleyin.")
        cap.release()
        return None

    # Veritabanından fotoğrafları çekme
    def fetch_student_photos():
        query = "SELECT ogrenci_id, fotograf FROM pages_ogrencifotograf"
        with connection.cursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()

        photos = []
        for row in rows:
            ogrenci_id, fotograf = row
            try:
                image = Image.open(io.BytesIO(fotograf))
                image_np = np.array(image)
                photos.append((ogrenci_id, image_np))
            except UnidentifiedImageError:
                print(f"Fotoğraf tanımlanamadı (ogrenci_id={ogrenci_id}).")
            except Exception as e:
                print(f"Fotoğraf işleme hatası (ogrenci_id={ogrenci_id}): {e}")
        return photos

    reference_images = fetch_student_photos()

    if not reference_images:
        print("Veritabanından fotoğraf yüklenemedi.")
        cap.release()
        return None

    training_faces = []
    labels = []

    for ogrenci_id, ref_image in reference_images:
        try:
            gray = cv2.cvtColor(ref_image, cv2.COLOR_BGR2GRAY)
            faces = face_default.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
            for (x, y, w, h) in faces:
                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, (100, 100))
                training_faces.append(face)
                labels.append(ogrenci_id)
        except Exception as e:
            print(f"Yüz tanıma sırasında hata oluştu (ogrenci_id={ogrenci_id}): {e}")

    if not training_faces:
        print("Hiçbir referans yüz algılanamadı.")
        cap.release()
        return None

    try:
        recognizer.train(training_faces, np.array(labels))
    except Exception as e:
        print(f"Eğitim sırasında hata oluştu: {e}")
        cap.release()
        return None

    print("Eğitim tamamlandı. Kameradan yüz algılama başlıyor...")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Kameradan görüntü alınamadı.")
            break

        # Görüntüyü ekrana göster
        cv2.imshow("Kamera Görüntüsü", frame)

        # Yüz algılama
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_default.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        for (x, y, w, h) in faces:
            detected_face = gray[y:y+h, x:x+w]
            detected_face = cv2.resize(detected_face, (100, 100))

            # Yüz tanıma
            label, confidence = recognizer.predict(detected_face)

            if confidence < 80:
                print(f"Tanınan kişi ID: {label}, Güven: {confidence}")
                cap.release()
                cv2.destroyAllWindows()
                return label

        # 'q' tuşuna basılarak işlem sonlandırılabilir
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Yüz tanıma tamamlanamadı.")
    return None
