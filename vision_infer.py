import time

def process_frame(frame_id, resolution="1080p"):
    # Simulate matrix multiplication for convolution layers
    delay = 0.08
    time.sleep(delay)
    return f"Frame {frame_id} [{resolution}] -> Objects Detected: {frame_id % 3}"

def run_benchmark():
    print("Loading Vision Model into RAM...")
    time.sleep(1)
    
    frames = 60
    print(f"Running inference on {frames} frames...")
    for i in range(frames):
        if i % 15 == 0:
            print(process_frame(i))
            
    print("Benchmark complete.")

if __name__ == '__main__':
    run_benchmark()
