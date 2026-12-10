"""Interactive Yama LED verification. Run from the project root with the GUI closed."""
import argparse
import json
from pathlib import Path
from datetime import datetime
from yama import device


def read_state():
    with device.Yama() as kb, kb.session():
        p = kb.read_active_profile()
        return {"profile": p, "lighting": kb.read_lighting(p), "colors": kb.read_colors(p)}


def restore(state):
    p = state['profile']
    with device.Yama() as kb, kb.session():
        kb.write_colors(p, [tuple(c) for c in state['colors']])
        kb.write_lighting(p, **state['lighting'])
    with device.Yama() as kb, kb.session():
        if kb.read_colors(p) != [tuple(c) for c in state['colors']] or kb.read_lighting(p) != {**state['lighting'], 'color': tuple(state['lighting']['color'])}:
            raise RuntimeError('Lighting readback did not match backup.')


def illuminate(p, index):
    colors = [(0, 0, 0)] * device.LED_COUNT
    colors[index] = (0, 255, 0)
    with device.Yama() as kb, kb.session():
        kb.write_colors(p, colors)
        kb.write_lighting(p, mode=0x14, brightness=2, speed=3, direction=0, random=0, color=(0, 255, 0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--restore', type=Path, help='Restore a lighting backup created by this script')
    args = parser.parse_args()
    if args.restore:
        state = json.loads(args.restore.read_text(encoding='utf-8'))
        if state.get('format') != 'yama-led-diagnostic/1' or state.get('profile') not in range(device.PROFILES) or len(state.get('colors', [])) != device.LED_COUNT:
            raise ValueError('Invalid diagnostic backup')
        if input('Restore this backup to its original profile? Type YES: ') == 'YES':
            restore(state)
            print('Restored and verified.')
        return
    print('Close YamaControl and official Redragon software. Do not switch profiles during testing.')
    state = read_state()
    state['format'] = 'yama-led-diagnostic/1'
    if len(state['colors']) != device.LED_COUNT:
        raise RuntimeError('Incomplete lighting backup; no changes made.')
    folder = Path('Backups')
    folder.mkdir(exist_ok=True)
    stamp = datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    backup = folder / f'led-lighting-{stamp}.json'
    results = folder / f'led-results-{stamp}.json'
    with backup.open('x', encoding='utf-8') as f:
        json.dump(state, f, indent=2)
    print(f'Backup: {backup}\nActive profile: P{state["profile"]+1}')
    print('Only lighting is changed; macros and keymaps are not written.')
    if input('Start LED test? Type YES: ') != 'YES':
        return
    observations = {}
    # First pass: shared reference keys and ANSI-specific positions.
    indices = [0, 7, 21, 36, 53, 54, 55, 63, 73, 74, 75, 76, 84, 85, 86, 95, 97, 108, 109, 111, 113, 124]
    try:
        for index in indices:
            illuminate(state['profile'], index)
            answer = input(f'LED {index}: which key is green? (none / multiple keys / q to quit): ').strip()
            if answer.lower() == 'q':
                break
            observations[str(index)] = answer or 'unknown'
            results.write_text(json.dumps(observations, indent=2, ensure_ascii=False), encoding='utf-8')
    finally:
        try:
            restore(state)
            print('Original lighting restored and verified.')
        except Exception as exc:
            print(f'RESTORE FAILED: {exc}\nReconnect keyboard and run:\npython verify_leds.py --restore "{backup}"')
            raise
        finally:
            print(f'Observations: {results}\nRecovery backup: {backup}')


if __name__ == '__main__':
    main()
