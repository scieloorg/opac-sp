"""MongoDB integration helpers.

This module keeps the Flask integration deliberately small.  MongoEngine owns
the connection and PyMongo remains the underlying, officially supported
MongoDB driver.
"""

from math import ceil

from mongoengine import connect, disconnect


class MongoEngine:
    """Initialize MongoEngine from Flask's ``MONGODB_SETTINGS`` config."""

    def __init__(self):
        self.connection = None

    def init_app(self, app):
        settings = dict(app.config["MONGODB_SETTINGS"])
        database = settings.pop("db")
        alias = settings.pop("alias", "default")

        # Application factories and the test suite can initialize more than
        # one app in the same process.  Replace any connection for the alias so
        # it cannot retain settings from a previous app.
        disconnect(alias=alias)
        self.connection = connect(database, alias=alias, **settings)
        app.extensions["mongoengine"] = self


class Pagination:
    """Paginate a MongoEngine queryset without a Flask-specific ODM wrapper."""

    def __init__(self, queryset, page, per_page):
        self.queryset = queryset
        self.page = max(int(page), 1)
        self.per_page = max(int(per_page), 1)
        self.total = queryset.count()
        self.pages = int(ceil(self.total / float(self.per_page)))

        offset = (self.page - 1) * self.per_page
        self.items = list(queryset.skip(offset).limit(self.per_page))

    @property
    def has_prev(self):
        return self.page > 1

    @property
    def prev_num(self):
        return self.page - 1 if self.has_prev else None

    @property
    def has_next(self):
        return self.page < self.pages

    @property
    def next_num(self):
        return self.page + 1 if self.has_next else None
