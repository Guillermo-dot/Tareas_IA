#!/usr/bin/env python3
"""Tabular Q-learning for the 4x12 Sutton-Barto Cliff Walking task."""
from __future__ import annotations
import csv
import random
from pathlib import Path

ROWS, COLS = 4, 12
START, GOAL = (3, 0), (3, 11)
ACTIONS = ("N", "E", "S", "W")  # fixed tie-breaking order
DELTA = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
ALPHA, GAMMA, EPSILON, EPISODES, SEED, MAX_STEPS = 0.5, 1.0, 0.1, 500, 42, 200

class CliffWalking:
    def step(self, state, action):
        dr, dc = DELTA[action]
        r, c = state[0] + dr, state[1] + dc
        nxt = (r, c) if 0 <= r < ROWS and 0 <= c < COLS else state
        if nxt[0] == 3 and 1 <= nxt[1] <= 10:
            return START, -100, False
        return nxt, -1, nxt == GOAL

def empty_q():
    return { (r,c): {a: 0.0 for a in ACTIONS} for r in range(ROWS) for c in range(COLS) if (r,c) != GOAL }

def greedy_action(q, s):
    return max(ACTIONS, key=lambda a: q[s][a])

def choose_action(q, s, rng, epsilon):
    return rng.choice(ACTIONS) if rng.random() < epsilon else greedy_action(q,s)

def train():
    env, q, rng, returns = CliffWalking(), empty_q(), random.Random(SEED), []
    for _ in range(EPISODES):
        s, total = START, 0
        for _step in range(MAX_STEPS):
            a = choose_action(q,s,rng,EPSILON)
            nxt, reward, done = env.step(s,a)
            target = reward if done else reward + GAMMA * max(q[nxt].values())
            q[s][a] += ALPHA * (target-q[s][a])
            total += reward
            s = nxt
            if done: break
        returns.append(total)
    return env,q,returns

def evaluate(env,q):
    s, path, total = START, [START], 0
    for _ in range(MAX_STEPS):
        a=greedy_action(q,s)
        s,reward,done=env.step(s,a)
        total += reward; path.append(s)
        if done: return path,total
    raise RuntimeError('Greedy evaluation exceeded step cap')

def policy_text(q):
    arrows={'N':'↑','E':'→','S':'↓','W':'←'}
    lines=[]
    for r in range(ROWS):
        cells=[]
        for c in range(COLS):
            s=(r,c)
            cells.append(' S ' if s==START else ' G ' if s==GOAL else ' C ' if r==3 else f' {arrows[greedy_action(q,s)]} ')
        lines.append(''.join(cells))
    return '\n'.join(lines)

def write_outputs(returns):
    out=Path(__file__).resolve().parent
    with (out/'episode_returns.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['episode','return','moving_average_10'])
        for i,v in enumerate(returns): w.writerow([i+1,v,round(sum(returns[max(0,i-9):i+1])/len(returns[max(0,i-9):i+1]),3)])
    # Dependency-free SVG reward curve.
    vals=[sum(returns[max(0,i-9):i+1])/len(returns[max(0,i-9):i+1]) for i in range(len(returns))]
    W,H=900,420; left,right,top,bottom=65,20,25,55
    ymin,ymax=min(vals),0
    points=[]
    for i,v in enumerate(vals):
        x=left+i*(W-left-right)/(len(vals)-1); y=top+(ymax-v)*(H-top-bottom)/(ymax-ymin or 1)
        points.append(f'{x:.1f},{y:.1f}')
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">','<rect width="100%" height="100%" fill="white"/>',f'<line x1="{left}" y1="{top}" x2="{left}" y2="{H-bottom}" stroke="black"/><line x1="{left}" y1="{H-bottom}" x2="{W-right}" y2="{H-bottom}" stroke="black"/>',f'<polyline fill="none" stroke="#1769aa" stroke-width="2" points="{" ".join(points)}"/>',f'<text x="{W/2}" y="{H-12}" text-anchor="middle" font-family="sans-serif">Episodio (media móvil de 10)</text>',f'<text x="18" y="{H/2}" transform="rotate(-90 18 {H/2})" text-anchor="middle" font-family="sans-serif">Retorno</text>',f'<text x="{left-8}" y="{top+5}" text-anchor="end" font-family="sans-serif">{ymax:g}</text>',f'<text x="{left-8}" y="{H-bottom}" text-anchor="end" font-family="sans-serif">{ymin:g}</text>','</svg>']
    (out/'episode_returns.svg').write_text('\n'.join(svg))

def main():
    env,q,returns=train(); path,total=evaluate(env,q); write_outputs(returns)
    print(f'alpha={ALPHA}, gamma={GAMMA}, epsilon={EPSILON}, episodes={EPISODES}, seed={SEED}, max_steps={MAX_STEPS}')
    print('Greedy policy (S=start, G=goal, C=cliff):\n'+policy_text(q))
    print('Greedy path: '+' -> '.join(map(str,path)))
    print(f'Greedy steps: {len(path)-1}; return: {total}')
    print(f'Training return: first={returns[0]}, last={returns[-1]}, mean={sum(returns)/len(returns):.3f}, min={min(returns)}, max={max(returns)}')
    print('Outputs: episode_returns.csv, episode_returns.svg')
if __name__=='__main__': main()
