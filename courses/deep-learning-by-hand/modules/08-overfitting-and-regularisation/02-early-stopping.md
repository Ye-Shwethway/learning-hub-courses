# Early Stopping

Once you see validation loss begin to climb, why keep training? **Early stopping** watches `val_losses` epoch by epoch with two controls:

- **`patience`:** how many consecutive epochs without improvement to tolerate before halting.
- **`min_delta`:** minimum drop required (`val_losses[e] < best_loss - min_delta`) to count as a real improvement.

Crucially, when early stopping triggers at epoch `e`, you do **not** keep the degraded weights from epoch `e` — you restore the saved **checkpoint** from `best_epoch`!

<!-- page -->

## Worked Trace: Early Stopping with `patience = 2`

Trace `val_losses = [0.92, 0.58, 0.38, 0.45, 0.62, 0.85]` with `patience = 2`, `min_delta = 0.0`:

| Epoch `e` | `val_loss` | Improved? | `best_epoch` | `best_loss` | `wait` | Action |
| --- | --- | --- | --- | --- | --- | --- |
| `0` | `0.92` | init | `0` | `0.92` | `0` | save snapshot 0 |
| `1` | `0.58` | Yes (`< 0.92`) | `1` | `0.58` | `0` | save snapshot 1 |
| `2` | `0.38` | Yes (`< 0.58`) | **`2`** | **`0.38`** | `0` | save snapshot 2 |
| `3` | `0.45` | No | `2` | `0.38` | `1` | keep waiting |
| `4` | `0.62` | No | `2` | `0.38` | **`2`** | **STOP (`wait >= 2`)!** |

Returns `(stop_epoch=4, best_epoch=2, best_loss=0.38)` and `select_best_checkpoint` returns `snapshots[2]`.

```python
def early_stopping_epoch(val_losses, patience, min_delta=0.0):
    best_loss, best_epoch, wait = val_losses[0], 0, 0
    for e in range(1, len(val_losses)):
        if val_losses[e] < best_loss - min_delta:
            best_loss, best_epoch, wait = val_losses[e], e, 0
        else:
            wait += 1
            if wait >= patience:
                return e, best_epoch, best_loss
    return len(val_losses) - 1, best_epoch, best_loss

print(early_stopping_epoch([0.92, 0.58, 0.38, 0.45, 0.62, 0.85], patience=2))  # (4, 2, 0.38)
```

<!-- page -->

## Checkpoint & Patience Traps

**Watch out:**
- **Returning the stopping epoch's weights instead of `snapshots[best_epoch]`:** By the time `wait == patience`, the model has already overfit for `patience` epochs! Always restore the snapshot from `best_epoch`.
- **Setting `patience = 1` on noisy curves:** A single noisy bump halts training too early; give a small patience window (`2`–`5` epochs).

## Key Points
- Early stopping halts training once validation loss fails to improve by `min_delta` for `patience` consecutive epochs.
- Always restore the best saved checkpoint (`snapshots[best_epoch]`), not the final degraded weights.
