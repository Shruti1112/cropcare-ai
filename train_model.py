# train_model.py
import os
import json
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import GlobalAveragePooling2D, Dense, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# ----------------- Configuration -----------------
DATASET_DIR = r"C:\Users\Shruti Kadam\Documents\crop_disease_detection\dataset"  # absolute path
IMG_SIZE = 224
BATCH_SIZE = 2  # small batch size for small dataset
EPOCHS = 15
MODEL_DIR = "models"
LR = 1e-4
VALIDATION_SPLIT = 0.1   # or even 0.05 if dataset is very small  # ensures at least 1 image in validation

# Create model directory if not exists
if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

# ----------------- Model Builder -----------------
def build_model(num_classes, input_shape=(IMG_SIZE, IMG_SIZE, 3), dropout_rate=0.3):
    base = MobileNetV2(weights="imagenet", include_top=False, input_shape=input_shape)
    base.trainable = False
    x = GlobalAveragePooling2D()(base.output)
    x = Dropout(dropout_rate)(x)
    x = Dense(256, activation="relu")(x)
    x = Dropout(dropout_rate)(x)
    outputs = Dense(num_classes, activation="softmax")(x)
    return Model(inputs=base.input, outputs=outputs)

# ----------------- Main Training -----------------
def main():
    # Image augmentation & preprocessing
    datagen = ImageDataGenerator(
        preprocessing_function=preprocess_input,
        rotation_range=20,
        width_shift_range=0.1,
        height_shift_range=0.1,
        shear_range=0.1,
        zoom_range=0.1,
        horizontal_flip=True
    )

    # Training generator
    train_gen = datagen.flow_from_directory(
        DATASET_DIR,
        target_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        shuffle=True
    )



    num_classes = len(train_gen.class_indices)
    print("Detected classes:", train_gen.class_indices)

    # Build and compile model
    model = build_model(num_classes)
    model.compile(optimizer=Adam(LR), loss='categorical_crossentropy', metrics=['accuracy'])

    # Callbacks
    callbacks = [
        tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
        tf.keras.callbacks.ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=2, min_lr=1e-7)
    ]

    # Train model
    model.fit(
    train_gen,
    epochs=EPOCHS,
    callbacks=callbacks
    )

    # Save trained model
    model_path = os.path.join(MODEL_DIR, "model.h5")
    model.save(model_path)
    print(f"Saved model -> {model_path}")

    # Save class indices
    class_indices_path = os.path.join(MODEL_DIR, "class_indices.json")
    with open(class_indices_path, "w") as f:
        json.dump(train_gen.class_indices, f)
    print(f"Saved class indices -> {class_indices_path}")

if __name__ == "__main__":
    main()

