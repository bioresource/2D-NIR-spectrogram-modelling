import tensorflow as tf
from tensorflow.keras import layers, models

def AlexNet(input_shape=(298, 298, 1), problem_type='Regression', num_classes=10):
    inputs = layers.Input(shape=input_shape)

    # Conv block 1
    x = layers.ZeroPadding2D(padding=1)(inputs)
    x = layers.Conv2D(96, kernel_size=11, strides=4, padding='valid', kernel_initializer='he_normal', activation='relu')(x)
    x = layers.MaxPooling2D(pool_size=3, strides=2)(x)

    # Conv block 2
    x = layers.Conv2D(256, kernel_size=5, padding='same', kernel_initializer='he_normal', activation='relu')(x)
    x = layers.MaxPooling2D(pool_size=3, strides=2)(x)

    # Conv block 3
    x = layers.Conv2D(384, kernel_size=3, padding='same', kernel_initializer='he_normal', activation='relu')(x)

    # Conv block 4
    x = layers.Conv2D(384, kernel_size=3, padding='same', kernel_initializer='he_normal', activation='relu')(x)

    # Conv block 5
    x = layers.Conv2D(256, kernel_size=3, padding='same', kernel_initializer='he_normal', activation='relu')(x)
    x = layers.MaxPooling2D(pool_size=3, strides=2)(x)

    # Fully connected layers
    x = layers.Flatten()(x)
    x = layers.Dense(4096, activation='relu', kernel_initializer='he_normal')(x)
    x = layers.Dropout(0.5)(x)
    x = layers.Dense(4096, activation='relu', kernel_initializer='he_normal')(x)
    x = layers.Dropout(0.5)(x)

    # Output
    if problem_type == 'Regression':
        outputs = layers.Dense(1, activation='linear')(x)
    else:
        outputs = layers.Dense(num_classes, activation='softmax')(x)

    return models.Model(inputs, outputs, name='AlexNet')