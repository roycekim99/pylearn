"""
Design Twitter: worked solution

Idea: keep each user's own tweets with a running timestamp, only the last 10.
To build a feed, gather those short lists for the user and everyone they follow
and take the 10 with the highest timestamps.

Time: post, follow, unfollow O(1). Feed O(f log 10) for f followed users.
Space: O(users * 10 + follows).

Usual mistake: sorting by tweet id, or keeping one global list and scanning all
of it for every feed.
"""
import heapq
from collections import defaultdict, deque


class Twitter:
    def __init__(self):
        self.clock = 0
        self.tweets: defaultdict[int, deque] = defaultdict(lambda: deque(maxlen=10))
        self.following: defaultdict[int, set] = defaultdict(set)

    def post_tweet(self, user_id: int, tweet_id: int) -> None:
        self.clock += 1
        self.tweets[user_id].append((self.clock, tweet_id))

    def get_news_feed(self, user_id: int) -> list[int]:
        people = self.following[user_id] | {user_id}
        recent = (t for p in people for t in self.tweets.get(p, ()))
        return [tweet_id for _, tweet_id in heapq.nlargest(10, recent)]

    def follow(self, follower_id: int, followee_id: int) -> None:
        self.following[follower_id].add(followee_id)

    def unfollow(self, follower_id: int, followee_id: int) -> None:
        self.following[follower_id].discard(followee_id)
