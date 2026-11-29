def seo_tags(x,description,canonical_url,title,lang,route,prefix):
        x.meta(parent=x.headTag, name="description", content=description)
        x.link(parent=x.headTag, rel="canonical", href=canonical_url) 
        
        x.meta(parent=x.headTag, property="og:title", content=title)
        x.meta(parent=x.headTag, property="og:description", content=description)
        x.meta(parent=x.headTag, property="og:type", content="article")
        x.meta(parent=x.headTag, property="og:url", content=canonical_url)

        x.meta(parent=x.headTag, name="twitter:card", content="summary")
        x.meta(parent=x.headTag, name="twitter:title", content=title)
        x.meta(parent=x.headTag, name="twitter:description", content=description)

        if lang == "fa":
            fa_route = route
            en_route = route.removesuffix("/fa") 
        else:
            en_route = route
            fa_route = f"{route}/fa"

        base_domain = "https://nexelpy.net" 
        en_url = f"{base_domain}{prefix}{en_route}"
        fa_url = f"{base_domain}{prefix}{fa_route}"

        x.link(parent=x.headTag, rel="alternate", hreflang="en", href=en_url)
        x.link(parent=x.headTag, rel="alternate", hreflang="fa", href=fa_url)
        x.link(parent=x.headTag, rel="alternate", hreflang="x-default", href=en_url)