def retry_results(fetch, attempts):
    for attempt in range(attempts):
        try:
            return fetch()
        except TimeoutError:
            if attempt == attempts - 1:
                raise


retry_results(lambda: None, 2)  # → None
retry_results(lambda: (_ for _ in ()).throw(TimeoutError('slow')), 2)  # вызывает TimeoutError