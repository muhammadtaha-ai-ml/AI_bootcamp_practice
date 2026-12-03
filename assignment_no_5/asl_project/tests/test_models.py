import tensorflow as tf

from src.models import build_autoencoder, build_mlp, build_cnn


def test_build_autoencoder():
    model, encoder = build_autoencoder()

    assert model.input_shape == (None, 784)
    assert model.output_shape == (None, 784)
    assert encoder.output_shape == (None, 32)


def test_autoencoder_prediction():
    model, _ = build_autoencoder()

    sample = tf.random.normal((2, 784))
    output = model.predict(sample, verbose=0)

    assert output.shape == (2, 784)


def test_build_mlp():
    model = build_mlp()

    assert model.input_shape == (None, 784)
    assert model.output_shape == (None, 24)


def test_mlp_prediction():
    model = build_mlp()

    sample = tf.random.normal((2, 784))
    output = model.predict(sample, verbose=0)

    assert output.shape == (2, 24)


def test_build_cnn_with_augmentation():
    model = build_cnn(augment=True)

    assert model.input_shape == (None, 28, 28, 1)
    assert model.output_shape == (None, 24)


def test_build_cnn_without_augmentation():
    model = build_cnn(augment=False)

    assert model.input_shape == (None, 28, 28, 1)
    assert model.output_shape == (None, 24)


def test_cnn_prediction():
    model = build_cnn(augment=False)

    sample = tf.random.normal((2, 28, 28, 1))
    output = model.predict(sample, verbose=0)

    assert output.shape == (2, 24)