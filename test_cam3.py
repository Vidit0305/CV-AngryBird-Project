import imageio.v3 as iio

print("Testing imageio...")
try:
    for frame in iio.imiter("<video0>"):
        print(f"Read frame of shape: {frame.shape}")
        break
except Exception as e:
    print(f"imageio failed: {e}")
