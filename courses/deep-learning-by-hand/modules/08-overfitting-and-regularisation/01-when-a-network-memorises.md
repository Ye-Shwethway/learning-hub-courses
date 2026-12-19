# When a Network Memorises

A neural network with enough hidden units can memorize noisy training examples instead of learning the underlying pattern. To spot memorisation early, track **both** training loss and validation loss after every epoch, plus the **generalisation gap** `val_loss - train_loss`.

- **Healthy learning:** both `train_loss` and `val_loss` drop together.
- **Overfitting (memorisation):** `train_loss` keeps falling toward `0`, while `val_loss` hits a minimum and starts **climbing**!

<!-- page -->

## Worked Trace: Memorisation Table Across 6 Epochs

| Epoch | `train_loss` | `val_loss` | Gap (`val - train`) | Diagnosis |
| --- | --- | --- | --- | --- |
| `0` | `0.90` | `0.92` | `+0.02` | Underfitting (early) |
| `1` | `0.55` | `0.58` | `+0.03` | Learning well |
| **`2`** | `0.30` | **`0.38`** | `+0.08` | **Best validation epoch!** |
| `3` | `0.15` | `0.45` | `+0.30` | Overfitting begins |
| `4` | `0.05` | `0.62` | `+0.57` | Memorising noise |
| `5` | `0.01` | `0.85` | `+0.84` | Severe overfitting |

Here `best_val_epoch = 2` (lowest `val_loss = 0.38`), `train_losses[-1] < train_losses[0]` (`0.01 < 0.90`), and `val_losses[-1] > min(val_losses)` (`0.85 > 0.38`) → `is_overfitting` returns **`True`**.

```python
def generalisation_summary(train_losses, val_losses):
    gaps = [v - t for t, v in zip(train_losses, val_losses)]
    best_ep = min(range(len(val_losses)), key=lambda i: val_losses[i])
    return gaps, best_ep

def is_overfitting(train_losses, val_losses):
    return train_losses[-1] < train_losses[0] and val_losses[-1] > min(val_losses)

tr = [0.90, 0.55, 0.30, 0.15, 0.05, 0.01]
va = [0.92, 0.58, 0.38, 0.45, 0.62, 0.85]
gaps, best_ep = generalisation_summary(tr, va)
print([round(g, 2) for g in gaps], best_ep, is_overfitting(tr, va))
```

<!-- page -->

## Reading Loss Curves Honestly

**Watch out:**
- **Watching only `train_loss`:** If you only print `train_loss`, epoch 5 (`0.01`) looks 30× better than epoch 2 (`0.30`) — even though validation loss more than doubled (`0.38 → 0.85`)! Always log validation loss alongside training loss.

## Key Points
- Overfitting happens when `train_loss` keeps dropping while `val_loss` reaches a minimum and climbs.
- The generalisation gap `val_loss - train_loss` widens rapidly once memorisation starts.
- Track `best_val_epoch` so you know when the model actually peaked.
