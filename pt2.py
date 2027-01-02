import torch

x = torch.tensor([1.0, 2.0, 3.0, 4.0])
y = torch.tensor([2.0, 4.0, 6.0, 8.0])

w = torch.tensor(0.5, requires_grad=True)

for step in range(20):
    pred = w * x
    loss = ((pred - y) ** 2).mean()
    loss.backward()
    with torch.no_grad():
        w -= 0.05 * w.grad
    w.grad.zero_()
    print(step, "loss:", round(loss.item(), 4), "w:", round(w.item(), 4))