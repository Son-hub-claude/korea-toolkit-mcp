# packages: tensorflow numpy
# task: train a Keras neural network
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

tf.random.set_seed(0)
rng = np.random.default_rng(0)
X = rng.random((1000, 20)).astype("float32")
y = (X.sum(axis=1) > 10).astype("int32")

model = keras.Sequential([
    keras.Input(shape=(20,)),
    layers.Dense(64, activation="relu"),
    layers.Dropout(0.2),
    layers.Dense(32, activation="relu"),
    layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer=keras.optimizers.Adam(1e-3), loss="binary_crossentropy", metrics=["accuracy"])
model.summary()

callbacks = [keras.callbacks.EarlyStopping(patience=3, restore_best_weights=True)]
history = model.fit(X, y, validation_split=0.2, epochs=10, batch_size=32, callbacks=callbacks, verbose=2)

loss, acc = model.evaluate(X, y, verbose=0)
print(f"loss={loss:.3f} acc={acc:.3f}")

model.save("model.keras")
restored = keras.models.load_model("model.keras")
print(restored.predict(X[:3], verbose=0))
print(sorted(history.history))
