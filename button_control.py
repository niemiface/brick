import signal
import sys
import logging
from gpiozero import Button  # type: ignore
import vlc  # type: ignore

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger(__name__)

try:
    instance = vlc.Instance()
    media_player = instance.media_player_new()
except Exception as e:
    log.error("Failed to initialize VLC: %s", e)
    sys.exit(1)

try:
    button1 = Button(5, bounce_time=0.1)   # Play/Pause
    button2 = Button(6, bounce_time=0.1)   # Next Track
    button3 = Button(16, bounce_time=0.1)  # Previous Track
    button4 = Button(24, bounce_time=0.1)  # Stop
except Exception as e:
    log.error("Failed to initialize GPIO buttons: %s", e)
    sys.exit(1)


def button1_pressed():
    if media_player.is_playing():
        media_player.pause()
    else:
        media_player.play()

def button2_pressed():
    media_player.next()

def button3_pressed():
    media_player.previous()

def button4_pressed():
    media_player.stop()


button1.when_pressed = button1_pressed
button2.when_pressed = button2_pressed
button3.when_pressed = button3_pressed
button4.when_pressed = button4_pressed


def shutdown(signum, frame):
    log.info("Shutting down")
    media_player.stop()
    media_player.release()
    instance.release()
    for btn in (button1, button2, button3, button4):
        btn.close()
    sys.exit(0)


signal.signal(signal.SIGINT, shutdown)
signal.signal(signal.SIGTERM, shutdown)

log.info("Button controller running")
signal.pause()
