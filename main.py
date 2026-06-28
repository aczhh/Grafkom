import pygame
import sys

# Inisialisasi pygame
pygame.init()

# Konstanta Layar
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Warna (Tema Classic Windows)
COLOR_DESKTOP = (0, 128, 128)  # Warna teal khas desktop lawas
COLOR_TASKBAR = (192, 192, 192)
COLOR_START_BTN = (192, 192, 192)
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_BORDER_LIGHT = (255, 255, 255)
COLOR_BORDER_DARK = (128, 128, 128)
COLOR_HOVER_BG = (0, 0, 128)  # Biru tua untuk hover
COLOR_HOVER_FG = (255, 255, 255)
COLOR_TEXT = (0, 0, 0)
COLOR_MENU_BG = (192, 192, 192)
COLOR_SIDE_BANNER = (0, 0, 128)

# Setup Font (Mencoba font default sistem jika ms sans serif tidak ada)
try:
    font_main = pygame.font.SysFont('ms sans serif', 16, bold=False)
    font_bold = pygame.font.SysFont('ms sans serif', 16, bold=True)
    font_banner = pygame.font.SysFont('arial', 20, bold=True)
except:
    font_main = pygame.font.Font(None, 24)
    font_bold = pygame.font.Font(None, 24)
    font_bold.set_bold(True)
    font_banner = pygame.font.Font(None, 30)

# Setup Window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Tiruan Start Menu")
clock = pygame.time.Clock()

# Geometri Taskbar & Tombol Start
TASKBAR_HEIGHT = 40
taskbar_rect = pygame.Rect(0, SCREEN_HEIGHT - TASKBAR_HEIGHT, SCREEN_WIDTH, TASKBAR_HEIGHT)

START_BTN_WIDTH = 80
START_BTN_HEIGHT = 30
start_btn_rect = pygame.Rect(5, SCREEN_HEIGHT - TASKBAR_HEIGHT + 5, START_BTN_WIDTH, START_BTN_HEIGHT)

# Geometri Start Menu
MENU_WIDTH = 250
MENU_HEIGHT = 350
MENU_ITEM_HEIGHT = 40
SIDE_BANNER_WIDTH = 40

# State Menu
is_menu_open = False

# Daftar Item Menu
menu_items = [
    "Programs",
    "Documents",
    "Settings",
    "Find",
    "Help",
    "Run...",
    "Shut Down..."
]

def draw_3d_rect(surface, rect, bg_color, light_color, dark_color, invert=False):
    """Fungsi pembantu untuk menggambar kotak dengan efek 3D (timbul/tenggelam)."""
    # Gambar latar kotak
    pygame.draw.rect(surface, bg_color, rect)
    
    # Gambar border
    c_top_left = dark_color if invert else light_color
    c_bottom_right = light_color if invert else dark_color
    
    # Garis atas & kiri
    pygame.draw.line(surface, c_top_left, (rect.left, rect.top), (rect.right - 1, rect.top), 2)
    pygame.draw.line(surface, c_top_left, (rect.left, rect.top), (rect.left, rect.bottom - 1), 2)
    # Garis bawah & kanan
    pygame.draw.line(surface, c_bottom_right, (rect.left, rect.bottom - 1), (rect.right - 1, rect.bottom - 1), 2)
    pygame.draw.line(surface, c_bottom_right, (rect.right - 1, rect.top), (rect.right - 1, rect.bottom - 1), 2)

def draw_start_menu(surface, mouse_pos):
    """Fungsi untuk menggambar panel Start Menu secara manual."""
    # Hitung posisi menu (kiri bawah, tepat di atas tombol start)
    menu_x = 0
    menu_y = SCREEN_HEIGHT - TASKBAR_HEIGHT - MENU_HEIGHT
    menu_rect = pygame.Rect(menu_x, menu_y, MENU_WIDTH, MENU_HEIGHT)
    
    # 1. Gambar latar belakang menu (efek 3D timbul)
    draw_3d_rect(surface, menu_rect, COLOR_MENU_BG, COLOR_BORDER_LIGHT, COLOR_BORDER_DARK)
    
    # 2. Gambar banner samping (warna biru)
    banner_rect = pygame.Rect(menu_x + 2, menu_y + 2, SIDE_BANNER_WIDTH, MENU_HEIGHT - 4)
    pygame.draw.rect(surface, COLOR_SIDE_BANNER, banner_rect)
    
    # Teks pada banner samping (diputar 90 derajat)
    banner_text = font_banner.render("Windows 95", True, COLOR_WHITE)
    banner_text = pygame.transform.rotate(banner_text, 90)
    surface.blit(banner_text, (banner_rect.x + 5, banner_rect.bottom - banner_text.get_height() - 10))
    
    # 3. Gambar item-item pada menu
    start_y = menu_y + 5
    start_x = menu_x + SIDE_BANNER_WIDTH + 5
    item_width = MENU_WIDTH - SIDE_BANNER_WIDTH - 10
    
    for i, item_text in enumerate(menu_items):
        item_rect = pygame.Rect(start_x, start_y + i * MENU_ITEM_HEIGHT, item_width, MENU_ITEM_HEIGHT)
        
        # Cek efek Hover: apakah posisi mouse ada di dalam item ini?
        if item_rect.collidepoint(mouse_pos):
            pygame.draw.rect(surface, COLOR_HOVER_BG, item_rect)
            text_color = COLOR_HOVER_FG
        else:
            text_color = COLOR_TEXT
            
        # Gambar garis pemisah sebelum "Shut Down..."
        if item_text == "Shut Down...":
            pygame.draw.line(surface, COLOR_BORDER_DARK, (start_x, item_rect.top - 2), (start_x + item_width, item_rect.top - 2), 1)
            pygame.draw.line(surface, COLOR_BORDER_LIGHT, (start_x, item_rect.top - 1), (start_x + item_width, item_rect.top - 1), 1)
            
        # Render Teks (rata tengah secara vertikal)
        text_surface = font_main.render(item_text, True, text_color)
        text_y = item_rect.y + (MENU_ITEM_HEIGHT - text_surface.get_height()) // 2
        surface.blit(text_surface, (item_rect.x + 10, text_y))


def main():
    global is_menu_open
    
    while True:
        # Dapatkan koordinat kursor mouse
        mouse_pos = pygame.mouse.get_pos()
        
        for event in pygame.event.get():
            # Tangani event tutup jendela
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
                
            # Tangani event klik mouse
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Klik Kiri
                    # Jika tombol start diklik, buka/tutup menu
                    if start_btn_rect.collidepoint(event.pos):
                        is_menu_open = not is_menu_open
                    else:
                        # Jika menu terbuka, tapi klik di luar area menu, maka tutup menu
                        menu_x = 0
                        menu_y = SCREEN_HEIGHT - TASKBAR_HEIGHT - MENU_HEIGHT
                        menu_rect = pygame.Rect(menu_x, menu_y, MENU_WIDTH, MENU_HEIGHT)
                        if is_menu_open and not menu_rect.collidepoint(event.pos):
                            is_menu_open = False

        # ==========================================
        # PROSES MENGGAMBAR FRAME (RENDER)
        # ==========================================
        
        # 1. Bersihkan layar dengan warna desktop
        screen.fill(COLOR_DESKTOP)
        
        # 2. Gambar Taskbar (bilah bawah)
        draw_3d_rect(screen, taskbar_rect, COLOR_TASKBAR, COLOR_BORDER_LIGHT, COLOR_BORDER_DARK)
        
        # 3. Gambar Tombol Start
        # Jika menu sedang terbuka, buat efek tombol "ditekan" (invert border)
        draw_3d_rect(screen, start_btn_rect, COLOR_START_BTN, COLOR_BORDER_LIGHT, COLOR_BORDER_DARK, invert=is_menu_open)
        
        # Gambar teks "Start" di tengah tombol
        start_text = font_bold.render("Start", True, COLOR_BLACK)
        text_rect = start_text.get_rect(center=start_btn_rect.center)
        # Geser teks sedikit ke bawah kanan jika tombol sedang ditekan (efek 3D)
        if is_menu_open:
            text_rect.x += 1
            text_rect.y += 1
        screen.blit(start_text, text_rect)
        
        # 4. Gambar Start Menu jika state-nya True
        if is_menu_open:
            draw_start_menu(screen, mouse_pos)
            
        # Update layar dan batasi FPS
        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
