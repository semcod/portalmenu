<?php
declare(strict_types=1);

namespace Semcod\PortalMenu;

final class PortalMenu
{
    public const CDN = 'https://cdn.jsdelivr.net/gh/semcod/portalmenu@d49223130ed9d5654fb084e72eeecbc2fea0efae/portalmenu.js';

    public static function snippet(string $hub, array $options = []): string
    {
        $menuPath = $options['menuPath'] ?? null;
        $attrs = [
            'src="' . htmlspecialchars($options['src'] ?? ($menuPath === null ? self::CDN : '/portalmenu.js'), ENT_QUOTES) . '"',
            'data-portalmenu-hub="' . htmlspecialchars($hub, ENT_QUOTES) . '"',
            'data-position="' . htmlspecialchars($options['position'] ?? 'bottom-right', ENT_QUOTES) . '"',
            'data-theme="' . htmlspecialchars($options['theme'] ?? 'dark', ENT_QUOTES) . '"',
            'data-title="' . htmlspecialchars($options['title'] ?? 'Portale', ENT_QUOTES) . '"',
        ];
        if (!empty($options['inline'])) {
            $attrs[] = 'data-inline="1"';
        }
        if ($menuPath !== null) {
            $attrs[] = 'data-menu-path="' . htmlspecialchars($menuPath, ENT_QUOTES) . '"';
        }
        return '<script ' . implode(' ', $attrs) . ' defer></script>';
    }

    public static function inject(string $html, string $hub, array $options = []): string
    {
        $tag = self::snippet($hub, $options);
        $pos = strpos($html, '</body>');
        return $pos === false ? $html . $tag : substr_replace($html, $tag, $pos, 0);
    }
}
