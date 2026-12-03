import tensorflow as tf
from tensorflow.keras import layers, Model



def build_autoencoder(input_dim=784, latent_dim=32):

    # Encoder
    encoder_input = layers.Input(shape=(input_dim,))

    x = layers.Dense(256, activation="relu")(encoder_input)
    x = layers.Dense(128, activation="relu")(x)

    latent = layers.Dense(
        latent_dim,
        activation="relu",
        name="latent_layer"
    )(x)

    encoder = Model(
        encoder_input,
        latent,
        name="encoder"
    )

    # Decoder
    decoder_input = layers.Input(shape=(latent_dim,))

    x = layers.Dense(128, activation="relu")(decoder_input)
    x = layers.Dense(256, activation="relu")(x)

    decoder_output = layers.Dense(
        input_dim,
        activation="sigmoid"
    )(x)

    decoder = Model(
        decoder_input,
        decoder_output,
        name="decoder"
    )

    # Complete autoencoder
    autoencoder_output = decoder(encoder(encoder_input))

    autoencoder = Model(
        encoder_input,
        autoencoder_output,
        name="autoencoder"
    )

    autoencoder.compile(
        optimizer="adam",
        loss="mse"
    )

    return autoencoder, encoder


def build_mlp(hidden_units=(256, 128), dropout=0.3, learning_rate=1e-3):

    model = tf.keras.Sequential([
        layers.Input(shape=(784,)),

        layers.Dense(hidden_units[0], activation="relu"),

        layers.Dense(hidden_units[1], activation="relu"),

        layers.Dropout(dropout),

        layers.Dense(24, activation="softmax")
    ])

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=learning_rate),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model    



def build_cnn(learning_rate=1e-3, augment=True):

    model_layers = [
        layers.Input(shape=(28, 28, 1))
    ]

    if augment:
        model_layers.extend([
            layers.RandomRotation(0.05),
            layers.RandomTranslation(0.1, 0.1),
            layers.RandomZoom(0.1)
        ])

    model_layers.extend([
        layers.Conv2D(32, (3, 3), activation="relu", padding="same"),
        layers.MaxPooling2D((2, 2)),

        layers.Conv2D(64, (3, 3), activation="relu", padding="same"),
        layers.MaxPooling2D((2, 2)),

        layers.Flatten(),
        layers.Dense(128, activation="relu"),
        layers.Dropout(0.3),
        layers.Dense(24, activation="softmax")
    ])

    model = tf.keras.Sequential(model_layers)

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=learning_rate),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model
