export async function checkBrevo(apiKey, fetcher = fetch) {
  if (!apiKey) return {connected:false, status:'not_configured'};

  try {
    const response = await fetcher('https://api.brevo.com/v3/account', {
      method:'GET',
      headers:{Accept:'application/json','api-key':apiKey},
      redirect:'manual',
      signal:AbortSignal.timeout(8000),
    });
    // Discard the account payload without changing the result if cancellation fails.
    await response.body?.cancel().catch(() => {});
    if (response.status === 200) return {connected:true,status:'ok'};
    if ([401,403].includes(response.status)) return {connected:false,status:'access_denied'};
    return {connected:false,status:'unavailable',http_status:response.status};
  } catch (error) {
    const cause = ['TimeoutError','AbortError'].includes(error?.name) ? 'timeout' : 'request_failed';
    return {connected:false,status:'unavailable',cause};
  }
}
