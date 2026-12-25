project('fourt2py', 'c', 'fortran',
    version : '0.1.0',
    default_options : [
        'optimization=3',
        'warning_level=1',
        'fortran_std=legacy',
    ]
)

py = import('python').find_installation(pure : false)

subdir('src')