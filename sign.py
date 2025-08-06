import cv2
import os

# User-defined variables
video_path = 'input.mp4'                                        # Path to your video file
sign_amount = 4                                                 # Number of signs used for the video (square grid)
sub_frame_height = 4                                            # How many lines fit each sign
sub_frame_width = 11                                            # How many characters fit each line
output_fps = 20                                                 # Desired frame rate
output_width = sign_amount * sub_frame_width                    # Total video width for all signs
output_height = sign_amount * sub_frame_height                  # Total video height for all signs
output_frames_dir = 'bad_apple_sign/data/bad_apple_sign/frames' # Directory to save processed frames
output_run_dir = 'bad_apple_sign/data/bad_apple_sign'           # Directory to save run commands
start_y = 66                                                    # Starting Y coordinate for the first sign
start_x = 13                                                    # Starting X coordinate for the first sign
fixed_z = -64                                                   # Starting Z coordinate for the first sign (fixed in this case)

def process_frame(frame, frame_idx):
    height, width, _ = frame.shape
    print(f"Processing frame {frame_idx} with dimensions {height}x{width}")
    current_frame = []
    # Each frame is divided into sub-frames of size sub_frame_width x sub_frame_height
    # Then convert pixel to either 0 or 1 for black or white (any non black/white pixel should be evaluated to the closest one)
    for y in range(0, height, sub_frame_height):
        for x in range(0, width, sub_frame_width):
            sub_frame = frame[y:y + sub_frame_height, x:x + sub_frame_width]
            # convert the sub_frame to black and white (1 and 0)
            gray = cv2.cvtColor(sub_frame, cv2.COLOR_BGR2GRAY)
            _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
            current_frame.append(binary)

    print(f"Processed frame {frame_idx}")
    return current_frame

def main():
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Error: Cannot open video file.")
        return

    # Get original video properties
    orig_fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(round(orig_fps / output_fps))

    frame_idx = 0
    saved_idx = 0

    video_data = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if frame_idx % frame_interval == 0:
            # Resize frame
            resized = cv2.resize(frame, (output_width, output_height), interpolation=cv2.INTER_AREA)
            frame_data = process_frame(resized, saved_idx)
            video_data.append(frame_data)
            saved_idx += 1

        frame_idx += 1

    cap.release()
    print(f"Processed {saved_idx} frames.")

    # Minecraft commands and data
    black = '{"type":"object","altas":"minecraft:blocks","sprite":"block/black_concrete"}'
    white = '{"type":"object","altas":"minecraft:blocks","sprite":"block/white_concrete"}'
    tick_commands = []
    base_command = "data modify block [x] [y] [z] front_text.messages[line] set value [pixel_line]"
    tick_command = "execute if score @p counter matches [frame] run function bad_apple_sign:frames/frame_[frame]"
    # Run for each pixel in video_data
    for frame_idx, frame in enumerate(video_data):
        print(f"Generating commands for frame {frame_idx}")
        commands = []
        frame_command = tick_command.replace("[frame]", str(frame_idx))
        tick_commands.append(frame_command)
        for sign_idx, sign in enumerate(frame):
            for line_idx, line in enumerate(sign):
                pixel_line = []
                for pixel in line:
                    # Convert pixel to black or white
                    if pixel:
                        pixel_line.append(black)
                    else:
                        pixel_line.append(white)
                # Join the pixel line into a string
                pixel_line_str = ','.join(pixel_line)
                x = start_x + (sign_idx % sign_amount)
                y = start_y - (sign_idx // sign_amount)
                command = base_command.replace("[x]", str(x)) \
                                      .replace("[y]", str(y)) \
                                      .replace("[z]", str(fixed_z)) \
                                      .replace("[line]", f'[{line_idx}]') \
                                      .replace("[pixel_line]", f'[{pixel_line_str}]')
                commands.append(command)

        # Save commands to a file
        with open(f'{output_frames_dir}/frame_{frame_idx}.mcfunction', 'w') as f:
            for command in commands:
                f.write(command + '\n')

    # Save tick commands to a file
    with open(f'{output_run_dir}/run.mcfunction', 'w') as f:
        for command in tick_commands:
            f.write(command + '\n')
    print("Commands saved to individual frame files.")


if __name__ == "__main__":
    main()