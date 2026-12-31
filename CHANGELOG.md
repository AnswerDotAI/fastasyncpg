# .giRelease notes

<!-- do not remove -->

## 0.1.10

### Bug Fixes

- Quote PostgreSQL identifiers consistently across queries and writes ([#26](https://github.com/AnswerDotAI/fastasyncpg/pull/26)), thanks to [@jph00](https://github.com/jph00)


## 0.1.9

### Bug Fixes

- Update claimed queue rows using their full primary key ([#25](https://github.com/AnswerDotAI/fastasyncpg/pull/25)), thanks to [@jph00](https://github.com/jph00)


## 0.1.8

### Bug Fixes

- List PostgreSQL columns in schema order and import generated field types ([#24](https://github.com/AnswerDotAI/fastasyncpg/pull/24)), thanks to [@jph00](https://github.com/jph00)


## 0.1.7

### Bug Fixes

- Reject bulk updates with missing primary keys and isolate notification subscriptions ([#23](https://github.com/AnswerDotAI/fastasyncpg/pull/23)), thanks to [@jph00](https://github.com/jph00)


## 0.1.6

### Bug Fixes

- Check the existing row's scope on PostgreSQL upserts ([#22](https://github.com/AnswerDotAI/fastasyncpg/pull/22)), thanks to [@jph00](https://github.com/jph00)


## 0.1.5

### Bug Fixes

- Fix scoped queries and mixed placeholders ([#21](https://github.com/AnswerDotAI/fastasyncpg/pull/21)), thanks to [@jph00](https://github.com/jph00)
- Use get_ipython magic registration in 00_core notebook and migrate to fastship ([#20](https://github.com/AnswerDotAI/fastasyncpg/pull/20)), thanks to [@jph00](https://github.com/jph00)


## 0.1.4

### New Features

- Raise AttributeError instead of KeyError for missing attributes in FRecord.`__getattr__` ([#19](https://github.com/AnswerDotAI/fastasyncpg/issues/19))


## 0.1.3

### New Features

- Support ?, :name, and $1 placeholders in Database.execute and Database.fetch ([#18](https://github.com/AnswerDotAI/fastasyncpg/issues/18))


## 0.1.2

### New Features

- Add fetchrow, fetchval, exists, and `one_or_none`; rename selectone/qone to one and item to `scalar_one` ([#17](https://github.com/AnswerDotAI/fastasyncpg/issues/17))


## 0.1.1

### New Features

- Add listen helper for PostgreSQL NOTIFY channels with automatic reconnection ([#16](https://github.com/AnswerDotAI/fastasyncpg/issues/16))


## 0.1.0

### New Features

- Resolve executor at call time via per-task ContextVar and per-loop pools: acquire/transaction yield the same Database, drop row.`_db` and `from_meta`, add unconnected Database() + connect() ([#15](https://github.com/AnswerDotAI/fastasyncpg/issues/15))


## 0.0.10

### Bugs Squashed

- Preserve `claim_one` status update when transaction aborts ([#14](https://github.com/AnswerDotAI/fastasyncpg/pull/14)), thanks to [@kafkasl](https://github.com/kafkasl)


## 0.0.9

### New Features

- Add audit events ([#12](https://github.com/AnswerDotAI/fastasyncpg/issues/12))

### Bugs Squashed

- Revert `claim_one` to yield before return ([#13](https://github.com/AnswerDotAI/fastasyncpg/pull/13)), thanks to [@curtis-allan](https://github.com/curtis-allan)


## 0.0.8

### Bugs Squashed

- p.evt check above yield in `claim_one` ([#11](https://github.com/AnswerDotAI/fastasyncpg/issues/11))


## 0.0.7

### New Features

- Add `Table.claim`/`claim_one` for `SELECT ... FOR UPDATE SKIP LOCKED` queue workers ([#10](https://github.com/AnswerDotAI/fastasyncpg/issues/10))


## 0.0.6

### New Features

- Add `Database.qone` method and refactor `item` to use it ([#9](https://github.com/AnswerDotAI/fastasyncpg/issues/9))


## 0.0.5

### New Features

- Add upserts, groupby methods; switch inserts/updates to executemany ([#8](https://github.com/AnswerDotAI/fastasyncpg/issues/8))


## 0.0.4

### New Features

- Add bulk inserts/updates methods with batched VALUES clauses ([#7](https://github.com/AnswerDotAI/fastasyncpg/issues/7))
- Add acquire/transaction context managers and `from_meta` for connection-scoped Database usage ([#6](https://github.com/AnswerDotAI/fastasyncpg/issues/6))


## 0.0.3

### New Features

- extract `create_from_schema` from create for raw SQL table creation ([#4](https://github.com/AnswerDotAI/fastasyncpg/issues/4))


## 0.0.2

### New Features

- Add named :param placeholders and attach `_db` to dataclass results ([#3](https://github.com/AnswerDotAI/fastasyncpg/issues/3))


## 0.0.1

### New Features

- Add ? placeholder support using sqlparse ([#2](https://github.com/AnswerDotAI/fastasyncpg/issues/2))
- Add `.count` and `.delete_where` to the Table class ([#1](https://github.com/AnswerDotAI/fastasyncpg/pull/1)), thanks to [@ncoop57](https://github.com/ncoop57)
