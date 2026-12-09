export async function checkBrevo(apiKey, fetcher = fetch) {
  if (!apiKey) return {connected:false, status:'not_configured'};

  try {
    const response = await fetcher('https://api.brevo.com/v3/account', {
      method:'GET',
      headers:{Accept:'application/json','api-key':apiKey},
      redirect:'error',
      signal:AbortSignal.timeout(8000),
    });
    await response.body?.cancel();
    if (response.status === 200) return {connected:true,status:'ok'};
    if ([401,403].includes(response.status)) return {connected:false,status:'access_denied'};
    return {connected:false,status:'unavailable'};
  } catch {
    return {connected:false,status:'unavailable'};
  }
}
