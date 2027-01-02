# Rejected Favorites save

Review B to H. Required outcome R1 says a definitive rejection must report failure and leave persisted membership unchanged. At H, favorites/save writes locally before the service response. The only rejection test, tests/save/reject, starts with an absent item, supplies a rejection, calls save and checks only result.isFailure. The supplied report shows that case passed on H. Line coverage for save is 100%. No other tests cover rejection.
