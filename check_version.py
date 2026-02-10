import h5py

f = h5py.File('deepfake_model.h5', 'r')
print('Attributes:', list(f.attrs.keys()))
if 'keras_version' in f.attrs:
    print('Keras version:', f.attrs['keras_version'])
if 'tensorflow_version' in f.attrs:
    print('TensorFlow version:', f.attrs['tensorflow_version'])
f.close()
