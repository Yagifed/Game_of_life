import pygame
import pygame_widgets
from pygame_widgets.button import Button


def next_generation(
    live_cells: set[tuple[int, int]], columns: int, rows: int
) -> set[tuple[int, int]]:
    neighbor_counts: dict[tuple[int, int], int] = {}
    for x, y in live_cells:
        for neighbor_x in range(max(0, x - 1), min(columns, x + 2)):
            for neighbor_y in range(max(0, y - 1), min(rows, y + 2)):
                if (neighbor_x, neighbor_y) != (x, y):
                    cell = (neighbor_x, neighbor_y)
                    neighbor_counts[cell] = neighbor_counts.get(cell, 0) + 1

    return {
        cell
        for cell, count in neighbor_counts.items()
        if count == 3 or (count == 2 and cell in live_cells)
    }


def main():
    pygame.init()
    Icon=pygame.image.load("Sprite-0001.png")
    pygame.display.set_icon(Icon)
    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("Jeu de la vie")
    play_font = pygame.font.SysFont("segoeuisymbol", 20)
    cell_size = 15
    columns = (WIDTH + cell_size - 1) // cell_size
    rows = (HEIGHT + cell_size - 1) // cell_size
    clicked_cells: set[tuple[int, int]] = set()
    simulation_running = False
    last_update = pygame.time.get_ticks()
    char='▶'
    def toggle_simulation():
        nonlocal simulation_running, last_update
        simulation_running = not simulation_running
        last_update = pygame.time.get_ticks()

    button = Button(screen, 0, 0, 30, 30, textColour="white", text='▶', font=play_font, fontSize=10, margin=0, inactiveColour=(20, 20, 20), pressedColour=(255, 255, 255), radius=0, onClick=toggle_simulation)

    running = True
    clock = pygame.time.Clock()
    while running:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.VIDEORESIZE:
                WIDTH, HEIGHT = event.size
                screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
                button.win = screen
                columns = (WIDTH + cell_size - 1) // cell_size
                rows = (HEIGHT + cell_size - 1) // cell_size
                clicked_cells = {
                    cell
                    for cell in clicked_cells
                    if cell[0] < columns and cell[1] < rows
                }
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y = event.pos
                if (
                    0 <= x < WIDTH
                    and 0 <= y < HEIGHT
                    and not (x < 30 and y < 30)
                ):
                    cell = (x // cell_size, y // cell_size)
                    if cell in clicked_cells and pygame.time.get_ticks() - last_update >= 100:
                        clicked_cells.remove(cell)
                    else:
                        clicked_cells.add(cell)
        if pygame.key.get_pressed()[pygame.K_SPACE] and pygame.time.get_ticks() - last_update >=100:
            toggle_simulation()

        now = pygame.time.get_ticks()
        if simulation_running and now - last_update >= 100:
            clicked_cells = next_generation(clicked_cells, columns, rows)
            last_update = now

        button.setText("⏸" if simulation_running else "▶")

        screen.fill("black")
        for i in range(columns):
            for j in range(rows):
                color = "white" if (i, j) in clicked_cells else (20, 20, 20)
                pygame.draw.rect(
                    screen,
                    color,
                    (i * cell_size, j * cell_size, cell_size, cell_size),
                )
        pygame_widgets.update(events)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()
    

main()

    