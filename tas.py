""" Module proposant la class Tas et les exceptions liées a cette classe. """

from typing import TypeVar, Any, Generic, List
from collections.abc import Callable, Iterable

T = TypeVar('T')

class TasErreur(Exception):
    """ Classe mère des exceptions liées au tas. """

class ElementNonComparableErreur(TasErreur):
    """ Exception levée lorsqu'un élément n'est pas comparable. """

class TasVideErreur(TasErreur):
    """ Exception levée lorsque l'on veut obtenir ou retirer le plus
    grand élément d'un tas vide. """

class Tas(Generic[T]): # cette classes est générique, paramétrée par le type T.
    """ Classe permettant de créer un tas.
    Un tas correspond à un type d'abre binaire. """

    def __init__(self, elements: Iterable[T] = tuple(), cle: Callable[[T], Any] = lambda x: x) \
    -> None:
        """ Initialise les attributs privés du tas """
        self._elements = []
        self._cle = cle
        for element in elements:
            self.ajouter(element)

    @property
    def est_vide(self) -> bool:
        """ Retourne True si le tas est vide.
        Retourne False sinon. """
        return not self._elements

    def __len__(self) -> int:
        """ Retourne la longueur du tableau contenant les éléments du tas."""
        return len(self._elements)

    @property
    def elements(self) -> list[T]:
        """ Retourne l'ensemble des éléments du tas. """
        return self._elements

    @property
    def cle(self):
        """ Retourne la clé de comparaison des éléments du tas. """
        return self._cle

    def ajouter(self, element):
        """ Ajoute un élément.
        Raise:
            ElementNonComparableErreur
            si l'élément n'est pas comparable avec d'autres instances de
            son type ou si l'élément n'est pas comparable avec les éléments
            déjà présents. """

        try:
            valeur = self._cle(element)
            for elem in self._elements:
                _ = valeur > self._cle(elem)
        except Exception as error:
            raise ElementNonComparableErreur("L'élément n'est pas comparable, \
            ajout impossible") from error

        self._elements.append(element)
        self._remonter(len(self._elements) -1 )

    def _remonter(self, index: int) -> None: # méthode privée car on l'utilise dans ajouter
        """ Remonte l'élément à sa bonne position afin de maintenir l'ordre du tas. """
        while index > 0:
            parent = (index-1) // 2
            if self._cle(self._elements[index]) > self._cle(self._elements[parent]):
                self._elements[index], self._elements[parent] = self._elements[parent], \
                self._elements[index]
                index = parent
            else:
                break

    def retirer(self) -> T: # suivre l'algorithme fourni par le sujet
        """ Retire et retourne le plus grand élément du tas. """
        if self.est_vide:
            raise TasVideErreur("Impossible de retirer l'élément, \
            cela résulterait à un tas vide")
        maximum = self._elements[0] # copie du plus grand élément
        dernier = self._elements.pop() # supprimer dernier élément du tableau
        if self._elements:
            self._elements[0] = dernier # copie de ce dernier élément en première case
            self._descendre(0) # descendre l'élément à la racine en sa bonne position
        return maximum

    def _descendre(self, index: int) -> None:
        """ Fait descendre l'élément à sa bonne position après le retrait
        de l'élément le plus grand. """
        taille = len(self._elements)
        while True:
            gauche = 2*index + 1
            droite = 2*index + 2
            plus_grand = index

            if gauche < taille and self._cle(self._elements[gauche]) > \
            self._cle(self._elements[plus_grand]):
                plus_grand = gauche
            if droite < taille and self._cle(self._elements[droite]) > \
            self._cle(self._elements[plus_grand]):
                plus_grand = droite
            if plus_grand == index:
                break

            self._elements[index], self._elements[plus_grand] = \
            self._elements[plus_grand], self._elements[index]
            index = plus_grand

    def element(self):
        """ Retire le plus grand élément du tas """
        if self.est_vide:
            raise TasVideErreur("Impossible de retirer l'élément, \
            cela résulterait à un tas vide")
        return self._elements[0]

    def __iter__(self) -> Iterable[T]:
        """ Itérer sur les éléments du tas. """
        return iter(sorted(self._elements, key=self._cle, reverse=True))
        # par défaut, sorted() trie du plus petit au plus grand

    def __contain__(self, element: T) -> bool:
        """ Savoir si un élément est peésent dans le tas
        à l'aide de l'opérateur in. """
        return element in self._elements

    def __repr__(self) -> str:
        """ Représentation formelle du tas. """
        return f"<Tas object {id(self)}>"

    def __str__(self) -> str:
        """Affichage informel en forme d’arbre binaire complet."""
        lines = []
        self._str_arbre(0, 0, lines)
        return '\n'.join(lines)

    def _str_arbre(self, index: int, indent: int, lines: List[str]) -> None:
        """ méthode privée """
        if index < len(self._elements):
            lines.append(' ' * indent + str(self._elements[index]))
            self._str_arbre(2 * index + 1, indent + 1, lines)
            self._str_arbre(2 * index + 2, indent + 1, lines)
