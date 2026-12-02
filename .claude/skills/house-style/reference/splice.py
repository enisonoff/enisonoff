"""re-render only [A, B) seconds and splice into an existing render; audio stays from the original"""
import sys, subprocess
sys.path.insert(0, '.'); import glasses as G
from PIL import Image
base, A, B, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
G.clean_edges(); W, H = G.W, G.H; fs = W * H * 3
f0, f1 = round(A * 30), round(B * 30)
src = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{f0/30:.4f}', '-i', G.V + '/raw.mp4', '-frames:v', str(f1 - f0), '-vf', 'fps=30,scale=1080:1920:flags=lanczos', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', 'seg.mp4'], stdin=subprocess.PIPE)
fi = f0
while True:
    b = src.stdout.read(fs)
    if len(b) < fs: break
    enc.stdin.write(G.compose(Image.frombuffer('RGB', (W, H), b), fi, fi / 30).convert('RGB').tobytes()); fi += 1
enc.stdin.close(); enc.wait(); print('seg frames', fi - f0)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', base, '-i', 'seg.mp4', '-filter_complex',
                f'[0:v]trim=end_frame={f0},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];[0:v]trim=start_frame={f1},setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1[v]',
                '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
print('wrote', out)
