# packages: keras torch numpy
# task: multi-backend Keras model with the functional API
import os

os.environ["KERAS_BACKEND"] = "torch"

import keras
import numpy as np
from keras import layers, ops

keras.utils.set_random_seed(1)
x = np.random.rand(256, 28, 28, 1).astype("float32")
y = np.random.randint(0, 10, 256)

inputs = keras.Input(shape=(28, 28, 1))
h = layers.Conv2D(8, 3, activation="relu")(inputs)
h = layers.MaxPooling2D()(h)
h = layers.Conv2D(16, 3, activation="relu")(h)
h = layers.GlobalAveragePooling2D()(h)
outputs = layers.Dense(10, activation="softmax")(h)
model = keras.Model(inputs, outputs)

model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
model.fit(x, y, batch_size=32, epochs=2, verbose=2)

probs = model.predict(x[:4], verbose=0)
print(ops.convert_to_numpy(ops.argmax(probs, axis=1)))
print("params:", model.count_params())
model.save_weights("cnn.weights.h5")
model.load_weights("cnn.weights.h5")
print("backend:", keras.backend.backend())
