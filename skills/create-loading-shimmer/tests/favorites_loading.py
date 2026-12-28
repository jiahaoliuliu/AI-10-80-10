"""Device-free presentation model for the Favorites example."""
from typing import NamedTuple


class Frame(NamedTuple):
    content: str
    slots: tuple
    clocks: int
    announce: bool


class FavoritesLoading:
    def __init__(self):
        self.was_loading = False

    def render(self, state, *, enabled=True, active=True, motion=True):
        content, slots = {
            'initial': ('loading', ('row',) * 3),
            'refresh': ('list', ()),
            'page': ('list', ('footer',)),
            'image': ('list', ('image',)),
            'success': ('list', ()),
            'empty': ('empty', ()),
            'error': ('retry', ()),
            'page_error': ('list_with_retry', ()),
        }[state]
        if not enabled:
            content, slots = 'fallback', ()
        loading = active and bool(slots)
        announce = loading and not self.was_loading
        self.was_loading = loading
        return Frame(content, slots, int(loading and motion), announce)
