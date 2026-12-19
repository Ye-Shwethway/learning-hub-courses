# Predicting with a Tree, Pruning & Ensembles

To predict a new row `x`, walk down from the root: if `x[node['feature']] <= node['threshold']`, go `'left'`; otherwise go `'right'`, until reaching a `'leaf'`.

## From One Tree to Ensembles (Concept)

Single trees are sensitive to small changes in training data. **Ensembles** combine many diverse trees:
- **Bagging** trains each tree on a different bootstrap sample (random sample with replacement) and averages/votes their predictions.
- **Random Forests** add one more twist: at each split, each tree considers only a random subset of features, making the trees more diverse and dramatically reducing variance!
