import numpy as np
from filters import zoom, shift, mirror, apply_filters, handle_key, main

frame = np.random.randint(0, 255, (240, 320, 3), dtype=np.uint8)


def test_size_stays_the_same():
    for s in [{'s': True, 't': False, 'l': False}, {'s': True, 't': True, 'l': True}]:
        assert apply_filters(frame, s).shape == frame.shape


def test_mirror_twice():
    assert (mirror(mirror(frame)) == frame).all()


def test_shift():
    out = shift(frame)
    assert (out[65, 0] == frame[0, 100]).all()
    assert out[:65].sum() == 0


def test_zoom_middle():
    img = np.zeros((200, 200, 3), np.uint8)
    img[90:110, 90:110] = 255
    assert zoom(img).sum() > 3.5 * img.sum()


def test_keys():
    st = {'s': False, 't': False, 'l': False}
    handle_key(st, 'S')
    assert st['s']
    handle_key(st, 'x')  # unknown key does nothing
    handle_key(st, 'l')
    handle_key(st, 'r')
    assert not any(st.values())


def test_no_camera():
    main('not_a_video.mp4')  # should just print a message, not crash
