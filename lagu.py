import time
import sys

def animate_text(text, typing_speed=0.025):  # Lebih cepat dari sebelumnya
    for char in text:
        print(char, end='', flush=True)
        time.sleep(typing_speed)
    print()  # Newline after finishing a line

lyrics = [
    "I want you to come claim it, I do",
    "What are you waiting for?",
    "Yeah, I want you to name it, I do",
    "Want you to make it yours",
    "It's like supernatural",
    "This love's possessin' me, but I don't mind at all",
    "It's like supernatural",
    "It's takin' over me, don't wanna fight the fall",
    "It's like supernatural",
]

# Durasi total video
total_duration = 30.88
# Estimasi typing speed
typing_speed = 0.025
# Hitung waktu delay antar baris setelah efek ketik
avg_line_length = sum(len(line) for line in lyrics) / len(lyrics)
avg_typing_time = avg_line_length * typing_speed
delay_per_line = total_duration / len(lyrics) - avg_typing_time

# Jalankan animasi
print("\n🎵 Ariana Grande - Supernatural (Lyrics Part) 🎵\n")
time.sleep(0.7)

for line in lyrics:
    animate_text(line, typing_speed)
    time.sleep(max(0, delay_per_line))
