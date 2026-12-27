def average_reference_raw(raw):
    """Add an EEG average-reference projector and return raw data and its info.

    The raw object is updated in place. Apply projections during epoching or
    inverse modeling so data, covariance and inverse use the same reference.
    """
    raw.set_eeg_reference(ref_channels="average", projection=True)
    info = raw.info
    return raw, info


def filter_raw(raw, l_freq=None, h_freq=None, n_jobs=None):
    """Filter raw data.

    Parameters
    ----------
    raw : mne.io.Raw
        The raw data to filter.
    l_freq : float | None
        The low cutoff frequency. If None, no high-pass filtering is applied.
    h_freq : float | None
        The high cutoff frequency. If None, no low-pass filtering is applied.

    Returns
    -------
    raw : mne.io.Raw
        The filtered raw data.
    """
    raw = raw.filter(l_freq=l_freq, h_freq=h_freq, n_jobs=n_jobs)
    return raw

def get_events(raw):
    """Find events in raw data.

    Parameters
    ----------
    raw : mne.io.Raw
        The raw data to find events from.

    Returns
    -------
    events : array-like
        The found events.
    """
    from mne import find_events
    events = find_events(raw)
    return events

find_events = get_events

def make_epochs(raw, events, event_id, tmin=-0.5, tmax=1, baseline=None):
    """Create epochs from raw data.

    Parameters
    ----------
    raw : mne.io.Raw
        The raw data to create epochs from.
    events : array, shape (n_events, 3)
        The events, e.g. of the recording from the input node or found with
        find_events.
    event_id : dict
        The event names and their values, e.g. from the input node. For events
        found with find_events, name their values in BIDS > Events and
        conditions.
    tmin : float
        The start time before each event.
    tmax : float
        The end time after each event.
    baseline : tuple | None
        The time interval to use for baseline correction.

    Returns
    -------
    epochs : mne.Epochs
        The created epochs.
    """
    from mne import Epochs
    epochs = Epochs(raw, events, event_id, tmin=tmin, tmax=tmax, baseline=baseline)
    return epochs

def compute_evoked(epochs, condition=None):
    """Compute the evoked response of each selected condition.

    Parameters
    ----------
    epochs : mne.Epochs
        The epochs to compute the evoked response from.
    condition : mne_nodes.backend.conditions.Condition
        The condition to compute the evoked response for. Select conditions
        defined in BIDS > Events and conditions; the node and the following
        nodes run once per condition. Without a selection, all trials are
        averaged.

    Returns
    -------
    evoked : mne.Evoked
        The evoked response of the condition.
    """
    # mne-nodes passes one condition per call.
    if condition is None:
        evoked = epochs.average()
    else:
        # mne-nodes passes a Condition, which selects its trials.
        evoked = condition.select(epochs).average()
        evoked.comment = condition.name
    return evoked

def grand_average_evoked(evoked):
	from mne import grand_average
	if not isinstance(evoked, list):
		print("Evoked has to be a list")
	else:
		evoked = grand_average(evoked)
		return evoked

def plot_evokeds(evoked):
    fig = evoked.plot()
    return fig

def plot_evoked_comparison(evoked):
    """Compare the evoked responses of all conditions and routes in one plot.

    Parameters
    ----------
    evoked : dict
        The evoked responses by condition name. Names used by several routes
        start with the route, e.g. ``compute_evoked-1/auditory``.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The figure comparing the conditions.
    """
    from mne.viz import plot_compare_evokeds as plot_compare

    fig = plot_compare(evoked, show=False)[0]
    return fig

def make_noise_covariance_raw(raw, n_jobs=None):
    from mne import compute_raw_covariance
    noise_cov = compute_raw_covariance(raw, n_jobs=n_jobs)
    return noise_cov

def make_noise_covariance_epochs(epochs, tmin=None, tmax=0, n_jobs=None):
    from mne import compute_covariance
    noise_cov = compute_covariance(epochs, tmin=tmin, tmax=tmax, n_jobs=n_jobs)
    return noise_cov

def get_forward_solution(info, trans, subject, n_jobs=None):
    """Compute a forward model, reusing existing watershed BEM surfaces."""
    from mne import (
        make_bem_model,
        make_bem_solution,
        make_forward_solution,
        setup_source_space,
    )

    src = setup_source_space(subject, n_jobs=n_jobs)
    bem_model = make_bem_model(subject)
    bem_solution = make_bem_solution(bem_model)
    fwd = make_forward_solution(info, trans, src, bem_solution)
    return fwd

def get_inverse_operator(info, fwd, noise_cov):
    from mne.minimum_norm import make_inverse_operator
    inv = make_inverse_operator(info, fwd, noise_cov)
    return inv

def make_source_estimate(evoked, inv, method='dSPM'):
    from mne.minimum_norm import apply_inverse
    stc = apply_inverse(evoked, inv, lambda2=1.0 / 9.0, method=method)
    return stc

def plot_source_estimate(stc):
    fig = stc.plot()
    return fig

def get_label_time_courses(stc, labels: list = []):
    from mne import extract_label_time_course
    time_courses = extract_label_time_course(stc, labels, src=stc.subject)
    return time_courses

def plot_label_time_courses(time_courses):
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots()
    for i, tc in enumerate(time_courses):
        ax.plot(tc.T, label=f'Label {i}')
    ax.set_xlabel('Time (samples)')
    ax.set_ylabel('Amplitude')
    ax.legend()
    return fig
