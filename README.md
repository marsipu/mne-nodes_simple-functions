# mne-nodes_simple-functions

This is a plugin for [mne-nodes](https://github.com/marsipu/mne-nodes), which contains some simple functions to get started with analysis with [mne-python](https://github.com/mne-tools/mne-python).

## Install and load

Run `python -m pip install .` (or `python -m pip install -e .` for development).
In mne-nodes, choose **Plugins > Load Installed Plugin...** and select
`simple_functions`. Installation alone does not activate the plugin.
For local loading without installation, select
`src/mne_nodes_simple_functions/simple_functions_config.json` using
**Plugins > Load Plugin from Path**.

## Events and conditions

`make_epochs` needs `events` and `event_id`. Connect them to the input node if
the recordings' `_events.tsv` has trial types. Otherwise, find the events with
`get_events` and name their values in **BIDS > Events and conditions**.

Define conditions there, too, and select them in `compute_evoked`. It computes
one evoked response per condition, and the following nodes, e.g. source
estimates and plots, run once per condition.

## Plots

Use the **plot** node of mne-nodes for all results, e.g. evoked data, source estimates
and the arrays of `get_label_time_courses`. Its view **Compare conditions** plots the
evoked data of all conditions together.

## EEG inverse modeling

For combined MEG/EEG source modeling, insert `average_reference_raw` before
epoching. Connect its `raw` output to the data-processing nodes and its `info`
output to forward/inverse modeling. It adds an average-reference projector in
place without immediately changing samples. Epoching and inverse modeling apply
the projector consistently; a custom EEG reference alone is not sufficient.
`get_forward_solution` reuses a complete set of existing BEM surfaces rather
than rerunning watershed or overwriting subject files on every pipeline run.

## Package structure and publishing

Runtime Python modules and JSON resources live in `src/mne_nodes_simple_functions/`.
The root contains `pyproject.toml`, `README.md` and the BSD-3-Clause `LICENSE`.
Wheels and source distributions explicitly include the package and its resources.
Versioning uses Git tags via Hatch-VCS, with a fallback for untagged source copies;
source distributions retain the built version when rebuilt without Git.

To release a version, [create a release](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)
on GitHub with a new tag such as `v0.1.0`. The workflow `release.yml` then builds the
package and attaches it to the release.

To build it yourself:

```shell
python -m pip install build
python -m build
```

Review the version, dependencies, licensing and package-index name before release.
After moving an existing checkout to this layout, reinstall editable installations
and restart mne-nodes.
