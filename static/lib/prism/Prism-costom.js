
    if (typeof Prism !== 'undefined' && Prism.languages.python) {

        Prism.languages.nexelpy_python = Prism.languages.extend('python', {});


        Prism.languages.nexelpy_python = {
            'nexelpy-class': {
                pattern: /\b(Nexelpy|View|nexelpy|Plugin|Vapi|RestApi)\b/,
                alias: 'class-name'
            },
            'nexelpy-method': {
                pattern: /\b(get|post|route|Response|@Route|@|run|home)\b/,
                alias: 'function'
            },
            'nexelpy-var': {
                pattern: /\b(app|x|__file__|__name__)\b/,
                alias: 'var'
            },
           'nexelpy-native-py': {
                pattern: /\b(from|import|return|if)\b/,
                alias: 'native'
            },
            // 'nexelpy-perantez': {
            //     pattern: /\(|\)/,
            //     alias: 'perantez'
            // },
            'nexelpy-powerBlue': {
                pattern: /\b(def|async)\b/,
                alias: 'powerBlue'
            },
            ...Prism.languages.nexelpy_python
        };

        Prism.languages.nexelpy = Prism.languages.nexelpy_python;


        document.querySelectorAll('code.language-python, code.language-py, code.language-nexelpy').forEach((codeElement) => {
            const rawCode = codeElement.textContent;
            let lang = 'python';
            if (codeElement.classList.contains('language-nexelpy')) {
                lang = 'nexelpy';
            }
            codeElement.innerHTML = Prism.highlight(rawCode, Prism.languages.nexelpy_python, lang);
        });
    }

