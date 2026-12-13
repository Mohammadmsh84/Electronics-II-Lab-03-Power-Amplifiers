from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

root = Path(__file__).resolve().parent
out = root / 'analysis'
out.mkdir(exist_ok=True)
plt.rcParams.update({'svg.fonttype': 'none', 'svg.hashsalt': 'lab',
                     'font.family': 'DejaVu Sans', 'axes.spines.right': False,
                     'axes.spines.top': False, 'axes.grid': True, 'grid.alpha': .22,
                     'axes.titleweight': 'bold', 'axes.labelcolor': '#23354d',
                     'text.color': '#172b43', 'font.size': 10.5})
blue, orange = '#185992', '#b74922'


def save(fig, name):
    fig.tight_layout(pad=1.5)
    fig.savefig(out / name, metadata={'Date': None})
    plt.close(fig)


fig, axes = plt.subplots(1, 3, figsize=(12.8, 3.9))
rows = ['stage,real_ohm,imag_ohm,magnitude_ohm']
for ax, stage, run in zip(axes, ['A', 'B', 'AB'], ['A07', 'B05', 'AB05']):
    payload = (root / f'LTspice/{stage}/{run}_Rout_Driven.raw').read_bytes()
    header, data = payload.split('Binary:\n'.encode('utf-16le'), 1)
    h = header.decode('utf-16le')
    names = [s.split()[1] for s in h.split('Variables:\n')[1].splitlines()]
    dtype = np.dtype([(names[0], '<f8')] + [(s, '<f4') for s in names[1:]])
    signals = np.frombuffer(data, dtype=dtype)
    offset = float(h.split('Offset:')[1].splitlines()[0])
    t = np.abs(signals['time']) + offset
    sample = np.linspace(.395, .400, 10000, endpoint=False)
    assert t.min() <= sample[0] and t.max() >= sample[-1]
    v = [np.interp(sample, t, signals[key]) for key in ('V(out)', 'V(out_hi)')]
    # Project five settled periods onto the fundamental, then difference the load currents.
    low, high = [2 * np.mean(w * np.exp(-2j * np.pi * 1000 * sample)) for w in v]
    z = -(high - low) / (high / 105 - low / 95)
    rows.append(f'{stage},{z.real:.6f},{z.imag:.6f},{abs(z):.6f}')
    for trace, load, color, style in zip(v, [95, 105], [blue, orange], ['-', '--']):
        ax.plot((sample[:2001:10] - .395) * 1e3, trace[:2001:10], style,
                color=color, label=f'{load} Ω')
    ax.set(title=f'Class {stage}   /   |Zout| = {abs(z):.2f} Ω',
           xlabel='Time from 395 ms (ms)', ylabel='Output (V)')
    ax.legend(ncol=2, loc='lower center', bbox_to_anchor=(.5, -.43), frameon=False)
(out / 'driven-loads.csv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
save(fig, 'driven-loads.svg')
