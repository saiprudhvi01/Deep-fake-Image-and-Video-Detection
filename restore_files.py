import os
import shutil

def main():
    source_dir = 'images/real'
    real_dest = 'archive/real_and_fake_face/training_real'
    fake_dest = 'archive/real_and_fake_face/training_fake'
    
    os.makedirs(real_dest, exist_ok=True)
    os.makedirs(fake_dest, exist_ok=True)
    
    for file in os.listdir(source_dir):
        if file.endswith('.jpg'):
            src_path = os.path.join(source_dir, file)
            if file.startswith('real_'):
                dest_path = os.path.join(real_dest, file)
                shutil.move(src_path, dest_path)
                print(f"Moved {file} to training_real")
            else:
                dest_path = os.path.join(fake_dest, file)
                shutil.move(src_path, dest_path)
                print(f"Moved {file} to training_fake")

if __name__ == "__main__":
    main()
