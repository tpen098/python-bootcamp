export default {
    async fetch(request, env) {
        const url = new URL(request.url);

        const match = url.hostname.match(
            /^python([1-4])\.tpen\.dev$/
        );

        if (!match) {
            return new Response("Not found", {
                status: 404
            });
        }

        url.pathname = `/day${match[1]}.pdf`;

        return env.ASSETS.fetch(
            new Request(url, request)
        );
    }
};
