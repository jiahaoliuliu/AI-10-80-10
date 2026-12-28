"""Device-free model of the Search host and its card actions."""


class RestaurantCard:
    def __init__(self, data, enabled=False):
        for key in ('id', 'name'):
            if not isinstance(data.get(key), str) or not data[key].strip():
                raise ValueError(key)
        if type(data.get('saved')) is not bool:
            raise ValueError('saved')
        tags = data.get('tags')
        if tags is not None and (not isinstance(tags, list) or
                                 not all(isinstance(tag, str) for tag in tags)):
            raise ValueError('tags')
        self.identity = data['id']
        self.name = data['name']
        self.tag_group = tuple(tags) if tags else None
        self.saved = data['saved']
        self.enabled = enabled
        self.pending = None

    @property
    def heart_visible(self):
        return self.enabled is True

    def tap(self, target):
        if target == 'row':
            return ('details', self.identity)
        if target == 'heart' and self.heart_visible and self.pending is None:
            self.pending = not self.saved
            return ('save', self.identity, self.pending)
        return None

    def complete(self, success):
        if success and self.pending is not None:
            self.saved = self.pending
        self.pending = None
