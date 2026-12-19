# Training a Perceptron: AND Works, XOR Fails

On any **linearly separable** dataset (like logical `AND` or `OR`), the perceptron learning rule is guaranteed to converge to 100% training accuracy.

On **XOR** (`(0,0)->0, (0,1)->1, (1,0)->1, (1,1)->0`), **no single straight line** can separate the `1`s from the `0`s — so a single-layer perceptron can never achieve 100% accuracy, no matter how many epochs you run!
