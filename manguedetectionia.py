# ─────────────────────────────────────────────
# IMPORTATIONS
# ─────────────────────────────────────────────
from ultralytics import YOLO
import cv2
import winsound   # Son Windows

# ─────────────────────────────────────────────
# CHARGEMENT DU MODÈLE YOLO
# ─────────────────────────────────────────────
model = YOLO("C:/Users/Admin/Downloads/best.pt")

# ─────────────────────────────────────────────
# OUVERTURE DE LA WEBCAM
# ─────────────────────────────────────────────
cap = cv2.VideoCapture(0)

# Vérifie si la caméra fonctionne
if not cap.isOpened():
    print("❌ Impossible d'ouvrir la webcam")
    exit()

# ─────────────────────────────────────────────
# PARAMÈTRES
# ─────────────────────────────────────────────
CONF_THRESHOLD = 0.80

# Variable pour éviter le bip continu
detection_active = False

# ─────────────────────────────────────────────
# BOUCLE PRINCIPALE
# ─────────────────────────────────────────────
while True:

    # Lecture image webcam
    ret, frame = cap.read()

    if not ret:
        print("❌ Erreur caméra")
        break

    # ─────────────────────────────────────────
    # DÉTECTION YOLO
    # ─────────────────────────────────────────
    results = model(frame, conf=CONF_THRESHOLD, verbose=False)

    # Image annotée automatiquement
    annotated_frame = results[0].plot()

    # Récupération des boîtes détectées
    boxes = results[0].boxes

    # ─────────────────────────────────────────
    # AUCUNE MANGUE
    # ─────────────────────────────────────────
    if len(boxes) == 0:

        detection_active = False

        cv2.rectangle(
            annotated_frame,
            (8, 8),
            (270, 40),
            (30, 30, 30),
            -1
        )

        cv2.putText(
            annotated_frame,
            "Pas de mangue | 0%",
            (12, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (150, 150, 150),
            2
        )

    # ─────────────────────────────────────────
    # MANGUE DÉTECTÉE
    # ─────────────────────────────────────────
    else:

        nb = len(boxes)

        # 🔔 Bip une seule fois
        if not detection_active:
            winsound.Beep(1000, 500)
            detection_active = True

        # Fond texte
        cv2.rectangle(
            annotated_frame,
            (8, 8),
            (320, 40),
            (30, 30, 30),
            -1
        )

        # Nombre de mangues
        cv2.putText(
            annotated_frame,
            f"{nb} mangue(s) detectee(s)",
            (12, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        # ─────────────────────────────────────
        # BOUCLE SUR LES DÉTECTIONS
        # ─────────────────────────────────────
        for i, box in enumerate(boxes):

            # Confiance
            conf = float(box.conf[0])
            pct = round(conf * 100)

            # Coordonnées boîte
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Texte
            label = f"Mangue {i+1} | {pct}%"

            # Affichage du texte
            cv2.putText(
                annotated_frame,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 100),
                2
            )

    # ─────────────────────────────────────────
    # MESSAGE DE SORTIE
    # ─────────────────────────────────────────
    cv2.putText(
        annotated_frame,
        "Appuie sur Q pour quitter",
        (8, annotated_frame.shape[0] - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (200, 200, 200),
        1
    )

    # ─────────────────────────────────────────
    # AFFICHAGE
    # ─────────────────────────────────────────
    cv2.imshow("Detection Mangue", annotated_frame)

    # Quitter avec Q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ─────────────────────────────────────────────
# FERMETURE
# ─────────────────────────────────────────────
cap.release()
cv2.destroyAllWindows()

print("✅ Détection terminée !")
