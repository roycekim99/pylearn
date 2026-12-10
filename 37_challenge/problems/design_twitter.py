"""
Design Twitter (LeetCode 355)
Pattern: Heap / priority queue

Build a very small social feed as a class `Twitter` with four methods:

    post_tweet(user_id, tweet_id)    the user posts a tweet
    get_news_feed(user_id)           ids of the 10 newest tweets posted by this
                                     user or anyone they follow, newest first
    follow(follower_id, followee_id)
    unfollow(follower_id, followee_id)

"Newest" means posted last. A larger tweet id does not mean a newer tweet.
Unfollowing someone you do not follow does nothing.

Example:
    t = Twitter()
    t.post_tweet(1, 5)
    t.get_news_feed(1)   ->  [5]
    t.follow(1, 2)
    t.post_tweet(2, 6)
    t.get_news_feed(1)   ->  [6, 5]
    t.unfollow(1, 2)
    t.get_news_feed(1)   ->  [5]

Constraints:
    1 <= user_id, follower_id, followee_id <= 500
    0 <= tweet_id <= 10_000, and every tweet id is used once
    at most 30_000 calls in total
"""
from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class Twitter:
    def __init__(self):
        todo()

    def post_tweet(self, user_id: int, tweet_id: int) -> None:
        todo()

    def get_news_feed(self, user_id: int) -> list[int]:
        todo()

    def follow(self, follower_id: int, followee_id: int) -> None:
        todo()

    def unfollow(self, follower_id: int, followee_id: int) -> None:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def feeds(calls):
        results = drive(solve, (), calls)
        return [r for call, r in zip(calls, results) if call[0] == "get_news_feed"]

    post, feed = "post_tweet", "get_news_feed"
    check("example: follow then unfollow", feeds, [[5], [6, 5], [5]],
          [(post, 1, 5), (feed, 1), ("follow", 1, 2), (post, 2, 6), (feed, 1),
           ("unfollow", 1, 2), (feed, 1)])
    check("empty feed for a new user", feeds, [[]], [(feed, 3)])
    check("only the 10 newest", feeds, [list(range(14, 4, -1))],
          [(post, 1, i) for i in range(15)] + [(feed, 1)])
    check("newest means posted last, not largest id", feeds, [[3, 50, 9]],
          [(post, 1, 9), (post, 1, 50), (post, 1, 3), (feed, 1)])
    check("two users interleaved", feeds, [[4, 3, 2, 1]],
          [("follow", 1, 2), (post, 1, 1), (post, 2, 2), (post, 1, 3), (post, 2, 4), (feed, 1)])
    check("following twice does not repeat tweets", feeds, [[7], []],
          [(post, 2, 7), ("follow", 1, 2), ("follow", 1, 2), (feed, 1),
           ("unfollow", 1, 2), (feed, 1)])
    check("following is one way", feeds, [[9]],
          [("follow", 1, 2), (post, 1, 8), (post, 2, 9), (feed, 2)])
    check("following yourself changes nothing", feeds, [[4, 3], [4, 3]],
          [(post, 1, 3), ("follow", 1, 1), (post, 1, 4), (feed, 1),
           ("unfollow", 1, 1), (feed, 1)])
    check("unfollow someone never followed", feeds, [[4]],
          [("unfollow", 1, 2), (post, 1, 4), (feed, 1)])
    check("tweets from before the follow show up", feeds, [[2, 1]],
          [(post, 2, 1), (post, 2, 2), ("follow", 1, 2), (feed, 1)])
    busy = [(post, 1, i) for i in range(10_000)] + [(feed, 2)] * 10_000
    check_fast("10,000 tweets then 10,000 feeds for a user who follows nobody",
               feeds, [[]] * 10_000, busy)
    follower = ([(post, 1, i) for i in range(10_000)] + [("follow", 2, 1)]
                + [(feed, 2)] * 10_000)
    check_fast("10,000 tweets then 10,000 feeds for a follower",
               feeds, [list(range(9999, 9989, -1))] * 10_000, follower)


run_problem(tests, Twitter)
